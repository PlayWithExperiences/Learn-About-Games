#!/usr/bin/env python3
"""Zero-extra-cost artifact storage (Option 1) for Learn About Games.

Images (infographic + mind_map) are converted to WebP via the repo's sharp helper and
uploaded together into the same active sharded public GitHub repository
(`Medill-East/LAG-Images-01`, rolling over automatically once a shard reaches the
configured size limit, default 800 MiB).

Slide decks (`.pptx`) are uploaded to a dedicated public Google Drive folder via `rclone`
(`scope=drive.file`, `--immutable`), verified by Drive server-side MD5 + byte length,
`rclone link` ID consistency, and unauthenticated public viewer + download checks.

When `<state_dir>/storage-config.json` is absent (and `LAG_STORAGE_CONFIG` is not set),
callers stay on the legacy PicGo path so in-flight legacy batches are never interrupted.
Once `mode == "option1"` is active, failures fail closed rather than silently writing large
files back to `Medill-East/IMGStorage`.
"""
from __future__ import annotations

import base64
import configparser
import datetime as dt
import hashlib
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import time
import urllib.error
import urllib.request
from urllib.parse import parse_qs, urlsplit
from typing import Callable


ROOT = Path(__file__).resolve().parent.parent
CONVERT_WEBP = ROOT / "automation" / "convert-webp.mjs"
DEFAULT_STATE_DIR = Path.home() / ".local/state/learn-about-games/notebooklm-daily"
DEFAULT_IMAGE_REPO_PREFIX = "Medill-East/LAG-Images-"
DEFAULT_IMAGE_SHARD_LIMIT_KB = 800 * 1024  # 800 MiB (stays safely below GitHub's 1 GiB guideline)
DEFAULT_GDRIVE_REMOTE = "lag-gdrive"
DEFAULT_GDRIVE_FOLDER = "Learn-About-Games-Slides"

SHARD_REPO_RE = re.compile(r"^([A-Za-z0-9_.-]+)/(LAG-Images-\d{2,})$")
REMOTE_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
DRIVE_FILE_ID_RE = re.compile(r"^[A-Za-z0-9_-]{15,80}$")
DRIVE_VIEW_URL_RE = re.compile(r"^https://drive\.google\.com/file/d/([A-Za-z0-9_-]{15,80})/view$")
SAFE_LOCAL_PROXY_RE = re.compile(r"^http://(?:127\.0\.0\.1|localhost):[0-9]{2,5}/?$")
FILENAME_RE = re.compile(r"^[0-9]{12,18}(?:-[A-Za-z0-9_-]+)?\.(?:webp|png|pptx|pdf)$")
PROXY_ENV_KEYS = ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy")
# Access-denied phrases on an unauthenticated Drive page.
# Note: Do NOT match raw `accounts.google.com/ServiceLogin` in HTML body because every public
# Google Drive viewer embeds a top-bar "Sign in" link; actual sign-in redirects are rejected via `final_url`.
DENIED_MARKERS = (
    b"you need access",
    b"request access",
    b"need permission",
    "需要访问权限".encode("utf-8"),
    "请求访问权限".encode("utf-8"),
)
PUBLIC_VIEW_MARKERS = (
    b"drive-viewer",
    b"docs-dm",
    b"og:title",
    b"_docs_flag_initialdata",
    b"drive.google.com/file/d/",
)


class StorageError(RuntimeError):
    """Raised when an Option 1 conversion, upload, or verification step fails."""


def resolve_bin(name: str, env_key: str) -> str:
    explicit = os.environ.get(env_key, "").strip()
    if explicit:
        return explicit
    for candidate in (f"/opt/homebrew/bin/{name}", f"/usr/local/bin/{name}"):
        if os.path.isfile(candidate) and os.access(candidate, os.X_OK):
            return candidate
    found = shutil.which(name)
    if found:
        return found
    raise StorageError(f"required binary not found: {name} (override via {env_key})")


def local_proxy_url(env: dict[str, str] | None = None) -> str | None:
    """Return macOS system loopback HTTP proxy URL only when no proxy env vars are set."""
    source_env = os.environ if env is None else env
    for key in PROXY_ENV_KEYS:
        if source_env.get(key, "").strip():
            return None
    proxies = urllib.request.getproxies()
    candidate = (proxies.get("https") or proxies.get("http") or "").strip()
    if SAFE_LOCAL_PROXY_RE.fullmatch(candidate):
        return candidate.rstrip("/")
    return None


def proxy_env(base_env: dict[str, str] | None = None) -> dict[str, str]:
    env = dict(os.environ if base_env is None else base_env)
    proxy = local_proxy_url(env)
    if proxy:
        for key in PROXY_ENV_KEYS:
            env[key] = proxy
    return env


def git_blob_sha1(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def file_hashes(path: Path) -> dict[str, str | int]:
    md5 = hashlib.md5()
    sha256 = hashlib.sha256()
    size = path.stat().st_size
    blob = hashlib.sha1(f"blob {size}\0".encode())
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            md5.update(chunk)
            sha256.update(chunk)
            blob.update(chunk)
    return {
        "bytes": size,
        "md5": md5.hexdigest(),
        "sha256": sha256.hexdigest(),
        "git_blob": blob.hexdigest(),
    }


def load_storage_config(state_dir: Path | None = None) -> dict:
    """Load Option 1 storage config; defaults to legacy only when no explicit path is given."""
    explicit_path = os.environ.get("LAG_STORAGE_CONFIG", "").strip()
    if explicit_path:
        config_path = Path(explicit_path)
        if not config_path.is_file():
            raise StorageError(f"explicit LAG_STORAGE_CONFIG does not exist: {config_path}")
    else:
        config_path = (state_dir or DEFAULT_STATE_DIR) / "storage-config.json"

    config: dict = {"mode": "legacy", "config_path": str(config_path)}
    if config_path.is_file():
        try:
            loaded = json.loads(config_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise StorageError(f"invalid storage config {config_path}: {exc}") from exc
        if not isinstance(loaded, dict):
            raise StorageError(f"storage config must be a JSON object: {config_path}")
        config.update(loaded)
    env_mode = os.environ.get("LAG_STORAGE_MODE", "").strip()
    if env_mode:
        config["mode"] = env_mode
    mode = config.get("mode", "legacy")
    if mode not in {"legacy", "option1"}:
        raise StorageError(f"unsupported storage mode: {mode!r}")
    config.setdefault("image_repo_prefix", DEFAULT_IMAGE_REPO_PREFIX)
    config.setdefault("image_shard_limit_kb", DEFAULT_IMAGE_SHARD_LIMIT_KB)
    config.setdefault("gdrive_remote", DEFAULT_GDRIVE_REMOTE)
    config.setdefault("gdrive_folder", DEFAULT_GDRIVE_FOLDER)
    config.setdefault("infographic_webp_quality", 82)
    return config


def _default_run(cmd: list[str], *, input_bytes: bytes | None = None, timeout: int = 300,
                 env: dict[str, str] | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd,
        input=input_bytes,
        capture_output=True,
        timeout=timeout,
        env=proxy_env(env),
        check=False,
    )


def _default_http_get(url: str, *, timeout: int = 120, max_bytes: int | None = None) -> tuple[int, str, dict[str, str], bytes]:
    env = proxy_env()
    proxy_map = {}
    if env.get("http_proxy") or env.get("HTTP_PROXY"):
        proxy_map["http"] = env.get("http_proxy") or env.get("HTTP_PROXY")
    if env.get("https_proxy") or env.get("HTTPS_PROXY"):
        proxy_map["https"] = env.get("https_proxy") or env.get("HTTPS_PROXY")
    handlers = [urllib.request.ProxyHandler(proxy_map)] if proxy_map else []
    opener = urllib.request.build_opener(*handlers)
    req = urllib.request.Request(url, headers={"User-Agent": "curl/8"})
    try:
        with opener.open(req, timeout=timeout) as resp:
            headers = {k.lower(): v for k, v in resp.headers.items()}
            body = resp.read(max_bytes) if max_bytes is not None else resp.read()
            return resp.status, resp.geturl(), headers, body
    except urllib.error.HTTPError as exc:
        headers = {k.lower(): v for k, v in exc.headers.items()} if exc.headers else {}
        body = exc.read(max_bytes) if max_bytes is not None else exc.read()
        return exc.code, exc.geturl(), headers, body


def convert_to_webp(
    src_png: Path,
    dst_webp: Path,
    *,
    mode: str,
    quality: int = 82,
    run_cmd: Callable = _default_run,
) -> dict:
    """Convert PNG -> WebP via automation/convert-webp.mjs and validate output container."""
    if not src_png.is_file() or src_png.stat().st_size < 16:
        raise StorageError(f"source PNG missing or empty: {src_png}")
    src_sha256 = file_hashes(src_png)["sha256"]
    node = resolve_bin("node", "LAG_NODE_BIN")
    cmd = [node, str(CONVERT_WEBP), str(src_png), str(dst_webp), f"--mode={mode}"]
    if mode == "lossy":
        cmd.append(f"--quality={int(quality)}")
    proc = run_cmd(cmd, timeout=180)
    if proc.returncode != 0:
        err = (proc.stderr or b"").decode("utf-8", errors="replace") if isinstance(proc.stderr, bytes) else str(proc.stderr)
        raise StorageError(f"WebP conversion failed ({proc.returncode}): {err.strip()[:400]}")
    out = (proc.stdout or b"").decode("utf-8", errors="replace") if isinstance(proc.stdout, bytes) else str(proc.stdout)
    try:
        meta = json.loads(out.strip().splitlines()[-1])
    except (IndexError, json.JSONDecodeError) as exc:
        raise StorageError(f"WebP converter returned unreadable output: {out[:300]}") from exc
    if not dst_webp.is_file() or dst_webp.stat().st_size < 64:
        raise StorageError(f"WebP output missing or unexpectedly small: {dst_webp}")
    header = dst_webp.read_bytes()[:12]
    if header[:4] != b"RIFF" or header[8:12] != b"WEBP":
        raise StorageError(f"WebP output has invalid header: {dst_webp}")
    meta["src_sha256"] = src_sha256
    return meta


def _parse_repo_prefix(prefix: str) -> tuple[str, str]:
    if "/" not in prefix:
        raise StorageError(f"image_repo_prefix must be '<owner>/<prefix>': {prefix!r}")
    owner, stem = prefix.split("/", 1)
    if not owner or not re.fullmatch(r"LAG-Images-", stem):
        raise StorageError(f"unsupported image_repo_prefix (must end with 'LAG-Images-'): {prefix!r}")
    return owner, stem


def _gh_json(args: list[str], *, input_bytes: bytes | None = None, timeout: int = 120,
             parse_json: bool = True, run_cmd: Callable = _default_run) -> tuple[int, dict | list | str | None, str]:
    gh = resolve_bin("gh", "LAG_GH_BIN")
    proc = run_cmd([gh, *args], input_bytes=input_bytes, timeout=timeout)
    stdout = (proc.stdout or b"").decode("utf-8", errors="replace") if isinstance(proc.stdout, bytes) else str(proc.stdout)
    stderr = (proc.stderr or b"").decode("utf-8", errors="replace") if isinstance(proc.stderr, bytes) else str(proc.stderr)
    if proc.returncode != 0:
        return proc.returncode, None, (stderr or stdout).strip()
    if not parse_json:
        return 0, stdout.strip(), ""
    if not stdout.strip():
        return 0, {}, ""
    try:
        return 0, json.loads(stdout), ""
    except json.JSONDecodeError as exc:
        raise StorageError(f"gh returned non-JSON output for {args}: {stdout[:300]}") from exc


def select_image_shard(
    config: dict,
    *,
    extra_bytes: int = 0,
    run_cmd: Callable = _default_run,
) -> tuple[str, str]:
    """Return `(owner/repo, default_branch)` for the active public WebP shard under limit_kb."""
    owner, stem = _parse_repo_prefix(config.get("image_repo_prefix", DEFAULT_IMAGE_REPO_PREFIX))
    limit_kb = int(config.get("image_shard_limit_kb", DEFAULT_IMAGE_SHARD_LIMIT_KB))
    if limit_kb <= 0:
        raise StorageError(f"image_shard_limit_kb must be positive: {limit_kb}")
    extra_kb = (extra_bytes + 1023) // 1024

    for index in range(1, 100):
        repo_name = f"{stem}{index:02d}"
        full_repo = f"{owner}/{repo_name}"
        rc, info, err = _gh_json(["api", "--hostname", "github.com", f"repos/{full_repo}"], run_cmd=run_cmd)
        if rc == 0 and isinstance(info, dict):
            if info.get("private") is not False or info.get("visibility") != "public":
                raise StorageError(f"image shard repo is not public: {full_repo}")
            branch = str(info.get("default_branch") or "")
            if branch != "main":
                raise StorageError(f"image shard repo {full_repo} default branch must be 'main', got {branch!r}")
            size_kb = int(info.get("size") or 0)
            if size_kb + extra_kb < limit_kb:
                return full_repo, branch
            continue
        if "404" in err or "Not Found" in err:
            create_rc, _, create_err = _gh_json(
                [
                    "repo", "create", full_repo,
                    "--public",
                    "--add-readme",
                    "--description", f"Learn About Games compressed WebP study images (shard {index:02d})",
                ],
                parse_json=False,
                run_cmd=run_cmd,
            )
            if create_rc != 0:
                raise StorageError(f"failed to create shard repo {full_repo}: {create_err[:400]}")
            verify_rc, created, verify_err = _gh_json(
                ["api", "--hostname", "github.com", f"repos/{full_repo}"],
                run_cmd=run_cmd,
            )
            if verify_rc != 0 or not isinstance(created, dict) or created.get("private") is not False:
                raise StorageError(f"created shard repo failed public verification ({full_repo}): {verify_err[:300]}")
            branch = str(created.get("default_branch") or "")
            if branch != "main":
                raise StorageError(f"created shard repo {full_repo} default branch must be 'main', got {branch!r}")
            return full_repo, branch
        raise StorageError(f"failed to query image shard {full_repo}: {err[:400]}")
    raise StorageError("exhausted image shard index range 01..99")


def upload_image_github(
    staged_webp: Path,
    config: dict,
    *,
    target_repo: tuple[str, str] | None = None,
    run_cmd: Callable = _default_run,
    http_get: Callable = _default_http_get,
    sleep: Callable[[float], None] = time.sleep,
) -> dict:
    """Upload one WebP image to the active GitHub shard repo and verify `/main/` SHA-256 readback."""
    filename = staged_webp.name
    if not FILENAME_RE.fullmatch(filename) or not filename.endswith(".webp"):
        raise StorageError(f"invalid WebP artifact filename: {filename}")
    raw = staged_webp.read_bytes()
    if len(raw) < 64 or raw[:4] != b"RIFF" or raw[8:12] != b"WEBP":
        raise StorageError(f"refusing to upload invalid WebP file: {staged_webp}")
    hashes = file_hashes(staged_webp)
    full_repo, branch = target_repo or select_image_shard(config, extra_bytes=len(raw), run_cmd=run_cmd)
    if branch != "main":
        raise StorageError(f"shard repo {full_repo} default branch must be 'main', got {branch!r}")

    payload = json.dumps({
        "message": f"Add {filename}",
        "branch": branch,
        "content": base64.b64encode(raw).decode("ascii"),
    }).encode("utf-8")
    rc, response, err = _gh_json(
        ["api", "--hostname", "github.com", "--method", "PUT", f"repos/{full_repo}/contents/{filename}", "--input", "-"],
        input_bytes=payload,
        timeout=180,
        run_cmd=run_cmd,
    )
    if rc != 0 or not isinstance(response, dict):
        raise StorageError(f"GitHub Contents API upload failed for {full_repo}/{filename}: {err[:400]}")
    remote_blob = (response.get("content") or {}).get("sha")
    commit_sha = (response.get("commit") or {}).get("sha")
    if remote_blob != hashes["git_blob"]:
        raise StorageError(f"GitHub blob mismatch for {full_repo}/{filename}: expected {hashes['git_blob']}, got {remote_blob}")
    if not isinstance(commit_sha, str) or not re.fullmatch(r"[0-9a-f]{40}", commit_sha):
        raise StorageError(f"GitHub upload did not return a valid commit SHA for {full_repo}/{filename}")

    canonical_url = f"https://raw.githubusercontent.com/{full_repo}/{branch}/{filename}"
    pinned_url = f"https://raw.githubusercontent.com/{full_repo}/{commit_sha}/{filename}"

    # Verify the exact canonical /main/ URL that will be stored in JSON.
    last_status = 0
    last_headers: dict[str, str] = {}
    remote_bytes = b""
    matched = False
    for attempt, delay in enumerate((2.0, 3.0, 4.0, 5.0, 0.0)):
        status, _, headers, body = http_get(canonical_url, timeout=120)
        last_status, last_headers, remote_bytes = status, headers, body
        if status == 200 and hashlib.sha256(body).hexdigest() == hashes["sha256"]:
            matched = True
            break
        if delay > 0:
            sleep(delay)

    if not matched:
        p_status, _, _, p_body = http_get(pinned_url, timeout=120)
        pinned_ok = p_status == 200 and hashlib.sha256(p_body).hexdigest() == hashes["sha256"]
        raise StorageError(
            f"canonical /main/ WebP readback failed for {canonical_url}: status={last_status}, "
            f"remote_bytes={len(remote_bytes)}, local_bytes={len(raw)}, pinned_commit_ok={pinned_ok}"
        )

    return {
        "url": canonical_url,
        "repo": full_repo,
        "branch": branch,
        "commit_sha": commit_sha,
        "local": filename,
        "bytes": hashes["bytes"],
        "local_bytes": hashes["bytes"],
        "remote_bytes": len(remote_bytes),
        "http_status": last_status,
        "content_type": last_headers.get("content-type"),
        "sha256": hashes["sha256"],
        "sha256_match": True,
        "git_blob": hashes["git_blob"],
        "storage": "github-webp-shard",
    }


def _rclone_spec(config: dict, filename: str | None = None) -> str:
    remote = str(config.get("gdrive_remote") or DEFAULT_GDRIVE_REMOTE).strip().rstrip(":")
    folder = str(config.get("gdrive_folder") or DEFAULT_GDRIVE_FOLDER).strip().strip("/")
    if not remote or not folder:
        raise StorageError("gdrive_remote and gdrive_folder must be configured for Option 1")
    return f"{remote}:{folder}/{filename}" if filename else f"{remote}:{folder}"


def _extract_drive_id_from_link(text: str) -> str | None:
    lines = [line.strip() for line in (text or "").splitlines() if line.strip()]
    if not lines:
        return None
    url = lines[-1]
    parsed = urlsplit(url)
    if parsed.scheme != "https" or parsed.netloc.lower() != "drive.google.com":
        return None
    qs_id = (parse_qs(parsed.query).get("id") or [None])[0]
    if isinstance(qs_id, str) and DRIVE_FILE_ID_RE.fullmatch(qs_id):
        return qs_id
    m = re.search(r"/(?:file/d|folders)/([A-Za-z0-9_-]{15,80})(?:/|$)", parsed.path)
    return m.group(1) if m else None


def list_gdrive_folder(
    config: dict,
    *,
    run_cmd: Callable = _default_run,
) -> dict[str, dict]:
    """List all files in the configured Google Drive folder keyed by Drive file ID."""
    rclone = resolve_bin("rclone", "LAG_RCLONE_BIN")
    target = _rclone_spec(config)
    proc = run_cmd(
        [rclone, "lsjson", "--hash", "--hash-type", "md5", "--files-only", target],
        timeout=120,
    )
    stdout = (proc.stdout or b"").decode("utf-8", errors="replace") if isinstance(proc.stdout, bytes) else str(proc.stdout)
    stderr = (proc.stderr or b"").decode("utf-8", errors="replace") if isinstance(proc.stderr, bytes) else str(proc.stderr)
    if proc.returncode != 0:
        raise StorageError(f"rclone lsjson failed for {target}: {(stderr or stdout).strip()[:400]}")
    try:
        entries = json.loads(stdout)
    except json.JSONDecodeError as exc:
        raise StorageError(f"rclone lsjson returned invalid JSON: {stdout[:300]}") from exc
    if not isinstance(entries, list):
        raise StorageError(f"rclone lsjson returned non-list payload: {type(entries).__name__}")
    result: dict[str, dict] = {}
    for entry in entries:
        if not isinstance(entry, dict) or entry.get("IsDir"):
            continue
        file_id = str(entry.get("ID") or "").strip()
        if not DRIVE_FILE_ID_RE.fullmatch(file_id):
            continue
        hashes = entry.get("Hashes") or {}
        md5 = str(hashes.get("md5") or hashes.get("MD5") or "").strip().lower()
        size = entry.get("Size")
        result[file_id] = {
            "id": file_id,
            "name": str(entry.get("Name") or ""),
            "size": int(size) if isinstance(size, int) else -1,
            "md5": md5,
        }
    return result


class _DownloadFormParser(HTMLParser):
    """Extract <form> tags and their contained <input name/value> pairs."""

    def __init__(self) -> None:
        super().__init__()
        self.forms: list[tuple[dict[str, str], dict[str, str]]] = []
        self._current_attrs: dict[str, str] | None = None
        self._current_inputs: dict[str, str] = {}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if t == "form":
            self._current_attrs = attr_map
            self._current_inputs = {}
        elif t == "input" and self._current_attrs is not None:
            name = attr_map.get("name", "").lower()
            if name:
                self._current_inputs[name] = attr_map.get("value", "")

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "form" and self._current_attrs is not None:
            self.forms.append((self._current_attrs, self._current_inputs))
            self._current_attrs = None
            self._current_inputs = {}


def _has_drive_download_confirm_form(body: bytes, file_id: str) -> bool:
    parser = _DownloadFormParser()
    try:
        parser.feed(body.decode("utf-8", errors="replace"))
        parser.close()
    except Exception:
        return False
    for attrs, inputs in parser.forms:
        action = attrs.get("action", "")
        is_download_form = (
            attrs.get("id", "").lower() == "download-form"
            or action.startswith("https://drive.usercontent.google.com/download")
        )
        if is_download_form and inputs.get("id") == file_id and "confirm" in inputs:
            return True
    return False


def verify_gdrive_public_view(
    file_id: str,
    *,
    http_get: Callable = _default_http_get,
) -> dict:
    """Confirm anonymous viewers reach both Drive preview and anonymous download without sign-in."""
    if not DRIVE_FILE_ID_RE.fullmatch(file_id):
        raise StorageError(f"invalid Google Drive file ID: {file_id!r}")

    # 1) Check the public preview URL (`/file/d/<ID>/view`).
    view_url = f"https://drive.google.com/file/d/{file_id}/view"
    status, final_url, headers, body = http_get(view_url, timeout=90)
    if status != 200:
        raise StorageError(f"Google Drive public viewer check failed for {view_url}: HTTP {status} (final={final_url})")
    parsed_final = urlsplit(final_url)
    exact_view_path = re.fullmatch(rf"/file/d/{re.escape(file_id)}(?:/view)?/?", parsed_final.path)
    if parsed_final.scheme != "https" or parsed_final.netloc.lower() != "drive.google.com" or not exact_view_path:
        raise StorageError(f"Google Drive viewer redirected unexpectedly: {final_url}")
    lower_body = body.lower()
    for marker in DENIED_MARKERS:
        if marker in lower_body:
            raise StorageError(f"Google Drive file requires sign-in or access permission: {view_url}")
    if file_id.encode("ascii") not in body or not any(m in lower_body for m in PUBLIC_VIEW_MARKERS):
        raise StorageError(f"Google Drive viewer response lacked public file markers: {view_url}")

    # 2) Probe anonymous download endpoint (bounded read): private files redirect to accounts.google.com or 403/404.
    dl_url = f"https://drive.google.com/uc?export=download&id={file_id}"
    dl_status, dl_final, dl_headers, dl_body = http_get(dl_url, timeout=90, max_bytes=65536)
    dl_host = urlsplit(dl_final).netloc.lower()
    if dl_status != 200 or (dl_host not in {"drive.google.com", "drive.usercontent.google.com"} and not dl_host.endswith(".googleusercontent.com")):
        raise StorageError(f"Google Drive anonymous download probe failed: HTTP {dl_status} final={dl_final}")
    dl_lower = dl_body.lower()
    if any(marker in dl_lower for marker in DENIED_MARKERS):
        raise StorageError(f"Google Drive anonymous download probe hit login/access gate: {dl_final}")
    dl_is_zip = dl_body[:2] == b"PK"
    dl_is_public_confirm = dl_host == "drive.usercontent.google.com" and _has_drive_download_confirm_form(dl_body, file_id)
    if not (dl_is_zip or dl_is_public_confirm):
        raise StorageError(f"Google Drive anonymous download probe returned unexpected payload (ct={dl_headers.get('content-type')})")

    return {
        "http_status": status,
        "final_url": final_url,
        "content_type": headers.get("content-type"),
        "download_probe": "zip-bytes" if dl_is_zip else "public-confirm-page",
    }


def upload_slides_gdrive(
    staged_pptx: Path,
    config: dict,
    *,
    run_cmd: Callable = _default_run,
    http_get: Callable = _default_http_get,
) -> dict:
    """Upload one PPTX slide deck to Google Drive via rclone, verify MD5 + size + public view."""
    filename = staged_pptx.name
    if not FILENAME_RE.fullmatch(filename) or not filename.endswith(".pptx"):
        raise StorageError(f"invalid PPTX artifact filename: {filename}")
    if not staged_pptx.is_file() or staged_pptx.stat().st_size < 50_000:
        raise StorageError(f"refusing to upload missing/empty PPTX: {staged_pptx}")
    if staged_pptx.read_bytes()[:2] != b"PK":
        raise StorageError(f"refusing to upload non-ZIP/PPTX file: {staged_pptx}")

    hashes = file_hashes(staged_pptx)
    rclone = resolve_bin("rclone", "LAG_RCLONE_BIN")
    remote_file = _rclone_spec(config, filename)

    # Strictly distinguish "not found" (rc=3) from network/API errors; refuse conflicting or duplicate remote files.
    probe = run_cmd([rclone, "lsjson", "--hash", "--hash-type", "md5", "--files-only", remote_file], timeout=90)
    probe_out = (probe.stdout or b"").decode("utf-8", errors="replace") if isinstance(probe.stdout, bytes) else str(probe.stdout)
    probe_err = (probe.stderr or b"").decode("utf-8", errors="replace") if isinstance(probe.stderr, bytes) else str(probe.stderr)
    already_identical = False
    if probe.returncode == 0:
        try:
            existing = json.loads(probe_out)
        except json.JSONDecodeError as exc:
            raise StorageError(f"rclone pre-check returned invalid JSON for {remote_file}: {probe_out[:300]}") from exc
        if not isinstance(existing, list):
            raise StorageError(f"rclone pre-check returned non-list payload for {remote_file}")
        if len(existing) > 1:
            raise StorageError(f"ambiguous duplicate remote Drive files named {filename}: {len(existing)} matches")
        if len(existing) == 1:
            ex = existing[0]
            ex_md5 = str(((ex.get("Hashes") or {}).get("md5") or (ex.get("Hashes") or {}).get("MD5") or "")).strip().lower()
            if ex.get("Size") != hashes["bytes"] or ex_md5 != hashes["md5"]:
                raise StorageError(f"remote Google Drive file already exists with different content: {remote_file}")
            already_identical = True
    elif probe.returncode == 3 and probe_out.strip() in {"", "[", "[]"}:
        # rclone v1.76.1 writes "[\n" before exiting with code 3 on directory/object not found.
        pass
    else:
        raise StorageError(f"rclone pre-check failed (rc={probe.returncode}) for {remote_file}: {(probe_err or probe_out).strip()[:400]}")

    if not already_identical:
        # --immutable forbids modifying an existing remote object even under concurrent races.
        copy_proc = run_cmd([rclone, "copyto", "--immutable", "--no-traverse", str(staged_pptx), remote_file], timeout=600)
        if copy_proc.returncode != 0:
            err = (copy_proc.stderr or b"").decode("utf-8", errors="replace") if isinstance(copy_proc.stderr, bytes) else str(copy_proc.stderr)
            raise StorageError(f"rclone copyto failed for {remote_file}: {err.strip()[:400]}")

    meta_proc = run_cmd([rclone, "lsjson", "--hash", "--hash-type", "md5", "--files-only", remote_file], timeout=120)
    meta_out = (meta_proc.stdout or b"").decode("utf-8", errors="replace") if isinstance(meta_proc.stdout, bytes) else str(meta_proc.stdout)
    meta_err = (meta_proc.stderr or b"").decode("utf-8", errors="replace") if isinstance(meta_proc.stderr, bytes) else str(meta_proc.stderr)
    if meta_proc.returncode != 0:
        raise StorageError(f"rclone lsjson verification failed for {remote_file}: {(meta_err or meta_out).strip()[:400]}")
    try:
        items = json.loads(meta_out)
    except json.JSONDecodeError as exc:
        raise StorageError(f"rclone lsjson returned invalid JSON after upload: {meta_out[:300]}") from exc
    if not isinstance(items, list) or len(items) != 1:
        raise StorageError(f"expected exactly one remote file at {remote_file}, got {len(items) if isinstance(items, list) else type(items)}")

    remote_meta = items[0]
    file_id = str(remote_meta.get("ID") or "").strip()
    remote_size = remote_meta.get("Size")
    remote_md5 = str(((remote_meta.get("Hashes") or {}).get("md5") or (remote_meta.get("Hashes") or {}).get("MD5") or "")).strip().lower()
    if not DRIVE_FILE_ID_RE.fullmatch(file_id):
        raise StorageError(f"rclone did not return a valid Drive file ID for {remote_file}: {file_id!r}")
    if remote_size != hashes["bytes"] or remote_md5 != hashes["md5"]:
        raise StorageError(
            f"Google Drive integrity mismatch for {remote_file}: "
            f"size {remote_size}!={hashes['bytes']} or md5 {remote_md5}!={hashes['md5']}"
        )

    # Ensure public viewer permission and verify returned link points to the exact same file ID.
    link_proc = run_cmd([rclone, "link", remote_file], timeout=90)
    link_out = (link_proc.stdout or b"").decode("utf-8", errors="replace") if isinstance(link_proc.stdout, bytes) else str(link_proc.stdout)
    link_err = (link_proc.stderr or b"").decode("utf-8", errors="replace") if isinstance(link_proc.stderr, bytes) else str(link_proc.stderr)
    if link_proc.returncode != 0:
        raise StorageError(f"rclone link failed for {remote_file}: {(link_err or link_out).strip()[:400]}")
    linked_id = _extract_drive_id_from_link(link_out)
    if linked_id != file_id:
        raise StorageError(f"rclone link returned mismatched Drive file ID ({linked_id!r} != {file_id!r}): {link_out.strip()[:200]}")

    public_check = verify_gdrive_public_view(file_id, http_get=http_get)
    view_url = f"https://drive.google.com/file/d/{file_id}/view"
    return {
        "url": view_url,
        "drive_file_id": file_id,
        "drive_folder": str(config.get("gdrive_folder") or DEFAULT_GDRIVE_FOLDER),
        "local": filename,
        "bytes": hashes["bytes"],
        "local_bytes": hashes["bytes"],
        "remote_bytes": remote_size,
        "md5": hashes["md5"],
        "md5_match": True,
        "integrity_method": "gdrive-md5+size",
        "verified": True,
        "http_status": public_check["http_status"],
        "content_type": public_check.get("content_type"),
        "download_probe": public_check.get("download_probe"),
        "public_view_verified": True,
        "storage": "gdrive",
    }


def upload_option1_artifacts(
    files: dict[str, Path],
    *,
    topic: str,
    artifacts_dir: Path,
    config: dict,
    stamp_fn: Callable[[], str] | None = None,
    run_cmd: Callable = _default_run,
    http_get: Callable = _default_http_get,
    sleep: Callable[[float], None] = time.sleep,
) -> dict[str, dict]:
    """Convert both images first, pick ONE shard repo for their combined size, upload both, then upload slides to Drive."""
    get_stamp = stamp_fn or (lambda: dt.datetime.now().strftime("%Y%m%d%H%M%S"))
    uploads: dict[str, dict] = {}
    converted: list[tuple[str, Path, dict]] = []

    for kind, mode, suffix in (
        ("infographic", "lossy", "infographic.webp"),
        ("mindmap", "lossless", "mindmap.webp"),
    ):
        ts = get_stamp()
        staged_webp = artifacts_dir / f"{ts}-{topic}-{suffix}"
        conv = convert_to_webp(
            files[kind],
            staged_webp,
            mode=mode,
            quality=int(config.get("infographic_webp_quality", 82)),
            run_cmd=run_cmd,
        )
        converted.append((kind, staged_webp, conv))
        sleep(1.0)

    total_image_bytes = sum(path.stat().st_size for _, path, _ in converted)
    target_repo = select_image_shard(config, extra_bytes=total_image_bytes, run_cmd=run_cmd)

    for kind, staged_webp, conv in converted:
        uploaded = upload_image_github(
            staged_webp,
            config,
            target_repo=target_repo,
            run_cmd=run_cmd,
            http_get=http_get,
            sleep=sleep,
        )
        uploaded["webp_conversion"] = conv
        uploaded["source_png_sha256"] = conv["src_sha256"]
        uploads[kind] = uploaded
        sleep(1.0)

    ts = get_stamp()
    staged_pptx = artifacts_dir / f"{ts}-{topic}-slides.pptx"
    shutil.copy(files["slides"], staged_pptx)
    uploads["slides"] = upload_slides_gdrive(staged_pptx, config, run_cmd=run_cmd, http_get=http_get)
    return uploads


def load_google_desktop_oauth_json(path: Path) -> tuple[str, str]:
    """Read a Google Cloud Desktop OAuth client JSON without ever echoing client_secret."""
    if not path.is_file():
        raise StorageError(f"OAuth client JSON file not found: {path}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise StorageError(f"invalid OAuth client JSON at {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise StorageError(f"OAuth client JSON must be an object: {path}")
    if "installed" not in data:
        if "web" in data:
            raise StorageError(
                "OAuth client JSON is a 'Web application' credential ('web'); "
                "create a 'Desktop app' ('installed') OAuth client instead."
            )
        raise StorageError(f"OAuth client JSON missing 'installed' desktop client block: {path}")
    block = data["installed"]
    if not isinstance(block, dict):
        raise StorageError(f"OAuth client JSON 'installed' block must be an object: {path}")
    client_id = str(block.get("client_id") or "").strip()
    client_secret = str(block.get("client_secret") or "").strip()
    if not client_id or any(ch.isspace() for ch in client_id) or not client_id.endswith(".apps.googleusercontent.com"):
        raise StorageError("OAuth client JSON has an invalid Google client_id")
    if not client_secret or any(ch.isspace() for ch in client_secret):
        raise StorageError("OAuth client JSON is missing a valid client_secret")
    return client_id, client_secret


def upsert_rclone_drive_oauth(
    conf_path: Path,
    remote: str,
    client_id: str,
    client_secret: str,
) -> None:
    """Safely write a drive.file remote's custom OAuth credentials into rclone.conf (mode 0600)."""
    if not REMOTE_NAME_RE.fullmatch(remote):
        raise StorageError(f"invalid rclone remote name: {remote!r}")
    cp = configparser.RawConfigParser()
    cp.optionxform = str  # Preserve exact option casing across existing remotes.
    if conf_path.is_file():
        cp.read(conf_path, encoding="utf-8")
    if cp.has_section(remote):
        existing_type = cp.get(remote, "type", fallback="").strip()
        existing_scope = cp.get(remote, "scope", fallback="").strip()
        if existing_type and existing_type != "drive":
            raise StorageError(
                f"refusing to overwrite existing non-drive remote {remote!r} (type={existing_type!r})"
            )
        if existing_scope and existing_scope != "drive.file":
            raise StorageError(
                f"refusing to overwrite existing remote {remote!r} with scope={existing_scope!r} (expected 'drive.file')"
            )
    else:
        cp.add_section(remote)

    cp.set(remote, "type", "drive")
    cp.set(remote, "scope", "drive.file")
    cp.set(remote, "client_id", client_id)
    cp.set(remote, "client_secret", client_secret)
    # Drop any stale token so rclone performs a clean handshake bound to the new OAuth client.
    cp.remove_option(remote, "token")

    conf_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = conf_path.with_suffix(conf_path.suffix + ".tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            cp.write(fh)
        os.chmod(tmp, 0o600)
        os.replace(tmp, conf_path)
    except Exception:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise


def artifact_fields_from_upload(kind: str, upload: dict) -> dict:
    """Build the durable JSON fields written under `result.artifacts.<key>`."""
    if upload.get("storage") == "gdrive":
        return {
            "url": upload["url"],
            "drive_file_id": upload["drive_file_id"],
            "md5": upload["md5"],
            "bytes": upload["bytes"],
        }
    out = {"url": upload["url"]}
    if upload.get("git_blob"):
        out["git_blob"] = upload["git_blob"]
    if upload.get("source_png_sha256"):
        out["source_png_sha256"] = upload["source_png_sha256"]
    return out
