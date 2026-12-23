#!/usr/bin/env python3
"""Release local NotebookLM duplicates after verifying the remote delivery.

Supports both legacy `Medill-East/IMGStorage` deliveries and Option 1 deliveries
(WebP images on sharded `Medill-East/LAG-Images-NN` repos + PPTX slide decks on
Google Drive verified by MD5 + byte size), plus pruning temporary `ocr-evidence`
`slide-*.png` rasters in healthy closed batches while preserving all JSON audit records.
"""

import argparse
from collections import Counter
from datetime import datetime
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tarfile
from urllib.parse import unquote, urlsplit
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
import artifact_storage  # noqa: E402


STATE = Path.home() / ".local/state/learn-about-games/notebooklm-daily"
MENTOR = Path(__file__).resolve().parents[2] / "AI-Life-Mentor"
MENTOR_ORIGINS = {
    "https://github.com/medill-east/ai-life-mentor",
    "git@github.com:medill-east/ai-life-mentor",
}
ARTIFACTS = ("infographic", "mind_map", "slide_deck")
MEDIA_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".pptx", ".pdf"}
OID = re.compile(r"[0-9a-f]{40}")
MD5_RE = re.compile(r"[0-9a-f]{32}")
SHA256_RE = re.compile(r"[0-9a-f]{64}")
SHARD_REPO_RE = re.compile(r"^LAG-Images-\d{2,}$")
DRIVE_URL_RE = re.compile(r"^https://drive\.google\.com/file/d/([A-Za-z0-9_-]{15,80})/view$")
OCR_ITEM_DIR_RE = re.compile(r"^youtube-([A-Za-z0-9_-]{11})$")
OCR_SLIDE_PNG_RE = re.compile(r"^slide-\d+\.png$")
HEALTHY_STOP_PREFIXES = ("daily_limit_reached", "no_candidate", "completed", "batch_limit_reached")
# Item directories the runner creates next to a batch: runs/<stamp>-item-<video_id>.
ITEM_DIR = re.compile(r"\d{4}-\d{2}-\d{2}T\d{6}-item-.+")


def command(*args, timeout=30):
    return subprocess.run(
        args,
        capture_output=True,
        check=True,
        timeout=timeout,
        env=artifact_storage.proxy_env(),
    ).stdout


def git(repo, *args):
    return command("git", "--no-optional-locks", "-C", str(repo), *args)


def has_mentor_origin(repo):
    origin = git(repo, "remote", "get-url", "origin").decode().strip().lower().removesuffix(".git")
    return origin in MENTOR_ORIGINS


def mentor_snapshot(repo):
    if not has_mentor_origin(repo):
        raise ValueError("AI-Life-Mentor origin 不匹配")
    ref = git(repo, "ls-remote", "--exit-code", "origin", "refs/heads/main").decode().split()
    if len(ref) != 2 or ref[1] != "refs/heads/main" or not OID.fullmatch(ref[0]):
        raise ValueError("AI-Life-Mentor 远端 main 未核对")
    try:
        git(repo, "cat-file", "-e", ref[0] + "^{commit}")
    except subprocess.CalledProcessError:
        git(repo, "fetch", "--no-tags", "--no-recurse-submodules", "origin", "main")
    git(repo, "cat-file", "-e", ref[0] + "^{commit}")
    return ref[0]


def parse_github_raw_url(url):
    """Return `(repo_name, ref, path)` for Medill-East/IMGStorage or LAG-Images-NN URLs."""
    parsed = urlsplit(url)
    parts = unquote(parsed.path).split("/")
    if parsed.scheme != "https" or parsed.netloc != "raw.githubusercontent.com" or parsed.query or parsed.fragment:
        return None
    if len(parts) < 5 or parts[1] != "Medill-East":
        return None
    repo_name = parts[2]
    if repo_name != "IMGStorage" and not SHARD_REPO_RE.fullmatch(repo_name):
        return None
    if any(part in {"", ".", ".."} for part in parts[4:]):
        return None
    return repo_name, parts[3], "/".join(parts[4:])


def parse_drive_url(url):
    m = DRIVE_URL_RE.fullmatch(url or "")
    return m.group(1) if m else None


def delivery_key(record):
    source = record["source"]["url"]
    urls = tuple(record["artifacts"][name]["url"] for name in ARTIFACTS)
    if not isinstance(source, str) or not source or any(not isinstance(url, str) or not url for url in urls):
        raise ValueError("来源或附件地址缺失")
    return source, urls


def _record_artifact_proofs(record):
    """Extract per-artifact remote integrity metadata bound to ONE delivered record."""
    proofs = {}
    for art_name in ARTIFACTS:
        art = record["artifacts"][art_name]
        url = art["url"]
        entry = {"url": url}
        blob = art.get("git_blob")
        if isinstance(blob, str) and OID.fullmatch(blob):
            entry["git_blob"] = blob
        src_sha = art.get("source_png_sha256")
        if isinstance(src_sha, str) and SHA256_RE.fullmatch(src_sha):
            entry["source_png_sha256"] = src_sha
        file_id = parse_drive_url(url)
        if file_id:
            expected_id = art.get("drive_file_id")
            md5 = str(art.get("md5") or "").strip().lower()
            size = art.get("bytes")
            if expected_id == file_id and MD5_RE.fullmatch(md5) and isinstance(size, int) and size > 0:
                entry["drive_file_id"] = file_id
                entry["md5"] = md5
                entry["bytes"] = size
        proofs[art_name] = entry
    return proofs


def delivered_inventory(repo, revision):
    """Return `(records, github_repos, has_drive, record_proofs, delivered_resource_ids)`."""
    archived = git(repo, "archive", "--format=tar", revision, "notebooklm-resources")
    records = set()
    github_repos = {}
    has_drive = False
    # Map delivery_key -> per-artifact proofs dict (or None if conflicting duplicates share a key).
    record_proofs = {}
    delivered_resource_ids = set()
    with tarfile.open(fileobj=io.BytesIO(archived)) as archive:
        for member in archive:
            if not member.isfile() or not member.name.endswith(".json"):
                continue
            try:
                record = json.load(archive.extractfile(member))
                if record.get("producer_status") != "ready":
                    continue
                key = delivery_key(record)
                proofs = _record_artifact_proofs(record)
                records.add(key)
                rid = record.get("resource_id")
                if isinstance(rid, str) and OCR_ITEM_DIR_RE.fullmatch(rid):
                    delivered_resource_ids.add(rid)
                if key in record_proofs:
                    if record_proofs[key] != proofs:
                        record_proofs[key] = None  # conflicting duplicate records: fail closed
                else:
                    record_proofs[key] = proofs
                for art_name in ARTIFACTS:
                    url = proofs[art_name]["url"]
                    gh = parse_github_raw_url(url)
                    if gh:
                        repo_name = gh[0]
                        github_repos[repo_name] = "master" if repo_name == "IMGStorage" else "main"
                    elif "drive_file_id" in proofs[art_name]:
                        has_drive = True
            except (KeyError, AttributeError, TypeError, ValueError):
                continue
    if not records:
        raise ValueError("远端没有可用于核对的交付记录")
    return records, github_repos, has_drive, record_proofs, delivered_resource_ids


def delivered_records(repo, revision):
    records, _, _, _, _ = delivered_inventory(repo, revision)
    return records


def repo_artifact_snapshot(repo_name, branch):
    repo = f"repos/Medill-East/{repo_name}"
    remote = f"https://github.com/Medill-East/{repo_name}.git"
    ref = command("git", "ls-remote", "--exit-code", remote, f"refs/heads/{branch}").decode().split()
    if len(ref) != 2 or ref[1] != f"refs/heads/{branch}" or not OID.fullmatch(ref[0]):
        raise ValueError(f"图床远端 {repo_name} {branch} 未核对")
    tree = json.loads(command("gh", "api", repo + "/git/trees/" + ref[0]))
    if tree.get("truncated") is not False or not tree.get("tree"):
        raise ValueError(f"图床 {repo_name} 文件列表不完整")
    blobs = {entry["path"]: (entry["size"], entry["sha"]) for entry in tree["tree"] if entry.get("type") == "blob"}
    return ref[0], blobs


def artifact_snapshot():
    return repo_artifact_snapshot("IMGStorage", "master")


def artifact_blob(url, revision, blobs, *, repo_snapshots=None, expected_blob=None):
    gh = parse_github_raw_url(url)
    if not gh:
        return None
    repo_name, ref, path = gh
    if repo_snapshots is not None:
        snap = repo_snapshots.get(repo_name)
        if not snap:
            return None
        expected_branch = "master" if repo_name == "IMGStorage" else "main"
        snap_rev, snap_blobs = snap
        if ref not in {expected_branch, snap_rev}:
            return None
        found = snap_blobs.get(path)
    else:
        if repo_name != "IMGStorage" or ref not in {"master", revision}:
            return None
        found = blobs.get(path)
    if found is None:
        return None
    if expected_blob is not None and found[1] != expected_blob:
        return None
    return found


def walk_files(directory):
    for root, dirs, files in os.walk(directory, followlinks=False):
        dirs[:] = sorted(
            d for d in dirs
            if d not in {".git", "publisher-clone", "ocr-evidence"} and not (Path(root) / d).is_symlink()
        )
        for name in sorted(files):
            file = Path(root) / name
            if not file.is_symlink():
                yield file


def batch_item_dirs(batch):
    """Item directories that belong to this batch, read from its driver log."""
    logs = sorted(batch.glob("*.log"))
    if not logs:
        return []
    parent = batch.parent.resolve()
    found = set()
    lines = []
    for log in logs:
        lines.extend(log.read_text(encoding="utf-8", errors="replace").splitlines())
    for line in lines:
        for match in re.finditer(r"\bdir=(\S.*?)\s*$", line):
            candidate = Path(match.group(1)).expanduser()
            try:
                resolved = candidate.resolve(strict=True)
            except OSError:
                continue
            if not resolved.is_dir() or candidate.is_symlink():
                continue
            if resolved.parent != parent or not ITEM_DIR.match(resolved.name):
                continue
            found.add(resolved)
    return sorted(found)


def healthy_closed_batch(batch):
    """True only when batch-report.json records a normal terminal stop_reason (not an error/abort)."""
    report = batch / "batch-report.json"
    if report.is_symlink():
        return False
    try:
        data = json.loads(report.read_text(encoding="utf-8"))
        reason = str(data.get("stop_reason") or "").strip()
        return any(reason.startswith(prefix) for prefix in HEALTHY_STOP_PREFIXES)
    except (OSError, ValueError, AttributeError):
        return False


def ocr_slide_pngs(batch, *, delivered_resource_ids=None):
    """Yield temporary `slide-NN.png` rasters under healthy closed `<batch>/ocr-evidence/youtube-*/`.

    Requires healthy terminal batch report, valid JSON OCR audit record, and (when provided)
    that the resource ID is verified delivered in remote AI-Life-Mentor `main`.
    """
    if not healthy_closed_batch(batch):
        return
    ocr_dir = batch / "ocr-evidence"
    if not ocr_dir.is_dir() or ocr_dir.is_symlink():
        return
    for sub in sorted(ocr_dir.iterdir()):
        if not sub.is_dir() or sub.is_symlink() or not OCR_ITEM_DIR_RE.fullmatch(sub.name):
            continue
        if delivered_resource_ids is not None and sub.name not in delivered_resource_ids:
            continue
        json_candidates = [ocr_dir / f"{sub.name}-summary.json", ocr_dir / f"{sub.name}.json"]
        has_valid_json = False
        for jf in json_candidates:
            if jf.is_file() and not jf.is_symlink():
                try:
                    json.loads(jf.read_text(encoding="utf-8"))
                    has_valid_json = True
                    break
                except (OSError, ValueError):
                    continue
        if not has_valid_json:
            continue
        for file in sorted(sub.iterdir()):
            if file.is_symlink() or not OCR_SLIDE_PNG_RE.fullmatch(file.name):
                continue
            info = file.lstat()
            if stat.S_ISREG(info.st_mode):
                yield file, info


def same_file(info, checked):
    return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns) == (
        checked.st_dev, checked.st_ino, checked.st_size, checked.st_mtime_ns, checked.st_ctime_ns
    )


def git_blob(file, size):
    digest = hashlib.sha1(f"blob {size}\0".encode())
    with file.open("rb") as data:
        for block in iter(lambda: data.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def file_md5(file):
    digest = hashlib.md5()
    with file.open("rb") as data:
        for block in iter(lambda: data.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def file_sha256(file):
    digest = hashlib.sha256()
    with file.open("rb") as data:
        for block in iter(lambda: data.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def delivered_proofs(urls, revision, blobs, *, repo_snapshots=None, drive_files=None,
                     per_artifact_proofs=None):
    """Return `(git_blob_map, drive_md5_map)` ONLY if EVERY artifact in this record is remotely verified."""
    if per_artifact_proofs is None:
        proofs_list = [{"url": u} for u in urls]
    else:
        proofs_list = [per_artifact_proofs[name] for name in ARTIFACTS]
    git_copies = {}
    drive_copies = {}
    for entry in proofs_list:
        url = entry["url"]
        blob = artifact_blob(
            url, revision, blobs,
            repo_snapshots=repo_snapshots,
            expected_blob=entry.get("git_blob"),
        )
        if blob is not None:
            git_copies[blob] = url
            continue
        file_id = entry.get("drive_file_id")
        if file_id and drive_files is not None:
            expected_size = entry.get("bytes")
            expected_md5 = entry.get("md5")
            remote = drive_files.get(file_id)
            if (remote and expected_size and expected_md5
                    and remote.get("size") == expected_size and remote.get("md5") == expected_md5):
                drive_copies[(expected_size, expected_md5)] = url
                continue
        return {}, {}
    return git_copies, drive_copies


def delivered_blobs(urls, revision, blobs):
    git_copies, _ = delivered_proofs(urls, revision, blobs)
    return git_copies


def duplicate_media(batch, records, revision, blobs, historical=False, *,
                    repo_snapshots=None, drive_files=None, record_proofs=None):
    files = list(walk_files(batch))
    verified_git = {}
    verified_drive = {}
    converted_webp_parents = {}
    if historical:
        verified_git[batch] = {}
        verified_drive[batch] = {}
        for key in sorted(records):
            per_art = None
            if record_proofs is not None:
                per_art = record_proofs.get(key)
                if per_art is None:
                    continue  # conflicting duplicate records: fail closed
            g_map, d_map = delivered_proofs(
                key[1], revision, blobs,
                repo_snapshots=repo_snapshots,
                drive_files=drive_files,
                per_artifact_proofs=per_art,
            )
            verified_git[batch].update(g_map)
            verified_drive[batch].update(d_map)
    for result in (file for file in files if file.name == "result.json"):
        try:
            parsed = json.loads(result.read_text(encoding="utf-8"))
            key = delivery_key(parsed)
            if key in records:
                per_art = None
                if record_proofs is not None:
                    per_art = record_proofs.get(key)
                    if per_art is None:
                        continue  # conflicting duplicate records: fail closed
                g_map, d_map = delivered_proofs(
                    key[1], revision, blobs,
                    repo_snapshots=repo_snapshots,
                    drive_files=drive_files,
                    per_artifact_proofs=per_art,
                )
                if len(g_map) + len(d_map) == len(ARTIFACTS):
                    verified_git.setdefault(result.parent, {}).update(g_map)
                    verified_drive.setdefault(result.parent, {}).update(d_map)
                    # Prune intermediate raw PNG ONLY when ALL 3 remote artifacts verified against
                    # THIS exact delivered record's hashes AND this record pins `source_png_sha256`.
                    if per_art is not None:
                        webp_sources = {}
                        for art_key, local_name in (("infographic", "infographic.png"), ("mind_map", "mindmap.png")):
                            delivered_art = per_art[art_key]
                            local_art = parsed["artifacts"][art_key]
                            art_url = delivered_art["url"]
                            if not art_url.endswith(".webp"):
                                continue
                            delivered_blob = delivered_art.get("git_blob")
                            delivered_src_sha = delivered_art.get("source_png_sha256")
                            if (delivered_blob and local_art.get("git_blob") == delivered_blob
                                    and delivered_src_sha and local_art.get("source_png_sha256") == delivered_src_sha):
                                webp_sources[local_name] = (art_url, delivered_src_sha)
                        if webp_sources:
                            converted_webp_parents[result.parent] = webp_sources
        except (OSError, KeyError, TypeError, ValueError):
            continue
    for file in files:
        if file.suffix.lower() not in MEDIA_SUFFIXES:
            continue
        info = file.lstat()
        if not stat.S_ISREG(info.st_mode):
            continue
        expected_git = next((verified_git[parent] for parent in file.parents if verified_git.get(parent)), None)
        if expected_git and any(size == info.st_size for size, _ in expected_git):
            blob = git_blob(file, info.st_size)
            if (info.st_size, blob) in expected_git and same_file(file.lstat(), info):
                yield file, info, blob, expected_git[info.st_size, blob], "artifact"
                continue
        expected_drive = next((verified_drive[parent] for parent in file.parents if verified_drive.get(parent)), None)
        if expected_drive and any(size == info.st_size for size, _ in expected_drive):
            md5 = file_md5(file)
            if (info.st_size, md5) in expected_drive and same_file(file.lstat(), info):
                yield file, info, md5, expected_drive[info.st_size, md5], "artifact"
                continue
        if file.parent.name == "artifacts" and file.parent.parent in converted_webp_parents:
            spec = converted_webp_parents[file.parent.parent].get(file.name)
            if spec:
                webp_url, expected_src_sha = spec
                actual_sha256 = file_sha256(file)
                if actual_sha256 == expected_src_sha and same_file(file.lstat(), info):
                    yield file, info, actual_sha256, webp_url, "converted-source-png"


def closed_batch(batch):
    report = batch / "batch-report.json"
    if report.is_symlink():
        return False
    try:
        data = json.loads(report.read_text(encoding="utf-8"))
        return bool(data.get("stop_reason"))
    except (OSError, ValueError, AttributeError):
        return False


def safe_clone(clone, mentor, remote):
    git_dir = clone / ".git"
    if clone.is_symlink() or git_dir.is_symlink() or not git_dir.is_dir():
        return False
    if not has_mentor_origin(clone):
        return False
    if any((git_dir / name).exists() for name in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "rebase-merge", "rebase-apply", "worktrees", "index.lock")):
        return False
    if git(clone, "status", "--porcelain=v1", "--untracked-files=all", "--ignored=matching").strip():
        return False
    refs = git(clone, "for-each-ref", "--format=%(refname) %(objectname)").decode().splitlines()
    commits = {git(clone, "rev-parse", "HEAD").decode().strip()}
    for ref in refs:
        name, oid = ref.split()
        if name not in {"refs/heads/main", "refs/remotes/origin/main", "refs/remotes/origin/HEAD"}:
            return False
        commits.add(oid)
    for oid in commits:
        try:
            git(mentor, "merge-base", "--is-ancestor", oid, remote)
        except subprocess.CalledProcessError:
            return False
    return True


def allocated(directory):
    return sum((Path(root) / name).lstat().st_blocks * 512
               for root, _, files in os.walk(directory, followlinks=False) for name in files)


def receipt(path, value):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.chmod(0o600)
    temporary.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", type=Path, default=Path(os.environ.get("LAG_NOTEBOOKLM_STATE_DIR", STATE)))
    parser.add_argument("--mentor-root", type=Path, default=Path(os.environ.get("LAG_AI_MENTOR_ROOT", MENTOR)))
    parser.add_argument("--batch-dir", type=Path, help="当前已结束并写完 batch-report.json 的批次")
    parser.add_argument("--apply", action="store_true", help="实际删除已证明为远端副本的本地文件")
    args = parser.parse_args()
    runs_path = args.state_dir / "runs"
    if runs_path.is_symlink():
        parser.error("runs 不能是符号链接")
    runs = runs_path.resolve(strict=True)
    mentor = args.mentor_root.resolve(strict=True)
    now = datetime.now(ZoneInfo("Asia/Shanghai"))
    if args.batch_dir:
        batch = args.batch_dir.absolute()
        if batch.parent != runs or batch.is_symlink() or not closed_batch(batch):
            parser.error("批次必须是 runs 的直接子目录，且已写完批次报告")
        batches = [batch]
    else:
        midnight = now.replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
        batches = [batch for batch in sorted(runs.iterdir()) if batch.is_dir() and not batch.is_symlink()
                   and batch.stat().st_mtime < midnight]
    remote = mentor_snapshot(mentor)
    issues = []
    repo_snapshots = {}
    drive_files = None
    has_drive = False
    record_proofs = {}
    delivered_resource_ids = set()
    revision = None
    blobs = {}
    try:
        records, github_repos, has_drive, record_proofs, delivered_resource_ids = delivered_inventory(mentor, remote)
        for repo_name, branch in sorted(github_repos.items()):
            repo_snapshots[repo_name] = repo_artifact_snapshot(repo_name, branch)
        if "IMGStorage" in repo_snapshots:
            revision, blobs = repo_snapshots["IMGStorage"]
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        stderr = getattr(exc, "stderr", b"")
        detail = stderr.decode(errors="replace").strip().splitlines()[-1] if stderr and stderr.strip() else str(exc)
        issues.append("远端附件核对失败，保留全部媒体文件。 " + detail[:300])
        records, repo_snapshots, has_drive, record_proofs, delivered_resource_ids, revision, blobs = set(), {}, False, {}, set(), None, {}

    if has_drive and records:
        try:
            storage_cfg = artifact_storage.load_storage_config(args.state_dir)
            drive_files = artifact_storage.list_gdrive_folder(storage_cfg)
        except (OSError, ValueError, artifact_storage.StorageError, subprocess.SubprocessError) as exc:
            issues.append("Google Drive 远端核对失败，保留全部 Drive 对应 PPTX 副本。 " + str(exc)[:300])
            drive_files = None

    plan = []
    ocr_parent_dirs = set()
    for batch in batches:
        if records:
            scopes = [batch, *batch_item_dirs(batch)] if args.batch_dir else [batch]
            historical = not args.batch_dir
            for scope in scopes:
                for file, info, digest, url, kind in duplicate_media(
                    scope, records, revision, blobs, historical=historical,
                    repo_snapshots=repo_snapshots, drive_files=drive_files, record_proofs=record_proofs,
                ):
                    plan.append((file, info, {"kind": kind, "path": str(file.relative_to(runs)),
                                              "blob": digest, "url": url, "allocated_bytes": info.st_blocks * 512,
                                              "status": "verified"}))
        if not issues:
            for file, info in ocr_slide_pngs(batch, delivered_resource_ids=delivered_resource_ids):
                ocr_parent_dirs.add(file.parent)
                plan.append((file, info, {"kind": "ocr-slide-png", "path": str(file.relative_to(runs)),
                                          "allocated_bytes": info.st_blocks * 512, "status": "verified"}))
        clone = batch / "publisher-clone"
        if clone.is_dir() and closed_batch(batch) and safe_clone(clone, mentor, remote):
            plan.append((clone, clone.lstat(), {"kind": "publisher-clone", "path": str(clone.relative_to(runs)),
                                                "allocated_bytes": allocated(clone), "status": "verified"}))
    outcome = {
        "at": now.isoformat(),
        "mentor_commit": remote,
        "artifact_commit": revision,
        "artifact_commits": {name: rev for name, (rev, _) in sorted(repo_snapshots.items())},
        "issues": issues,
        "mode": "apply" if args.apply else "preview",
        "entries": [entry for _, _, entry in plan],
    }
    if args.apply:
        output = runs.parent / ("retention-" + now.strftime("%Y%m%dT%H%M%S%f") + ".json")
        receipt(output, outcome)
        for file, info, entry in plan:
            try:
                if file.is_symlink() or not file.resolve().is_relative_to(runs) or not same_file(file.lstat(), info):
                    entry["status"] = "changed"
                elif entry["kind"] == "publisher-clone":
                    if safe_clone(file, mentor, remote):
                        shutil.rmtree(file)
                        entry["status"] = "removed"
                    else:
                        entry["status"] = "changed"
                else:
                    file.unlink()
                    entry["status"] = "removed"
            except (OSError, subprocess.SubprocessError) as exc:
                entry["status"] = "failed"
                entry["error"] = str(exc)
        for subdir in sorted(ocr_parent_dirs):
            try:
                if subdir.is_dir() and not subdir.is_symlink() and not any(subdir.iterdir()):
                    subdir.rmdir()
            except OSError:
                pass
        receipt(output, outcome)
    counted = "removed" if args.apply else "verified"
    acted = [entry for entry in outcome["entries"] if entry["status"] == counted]
    print(json.dumps({"mode": outcome["mode"], "counts": dict(Counter(entry["kind"] for entry in acted)),
                      "allocated_bytes": sum(entry["allocated_bytes"] for entry in acted),
                      "statuses": dict(Counter(entry["status"] for entry in outcome["entries"])),
                      "issues": issues,
                      **({"receipt": str(output)} if args.apply else {})}, ensure_ascii=False))
    return int(bool(issues) or (args.apply and len(acted) != len(plan)))


if __name__ == "__main__":
    raise SystemExit(main())
