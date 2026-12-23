"""Unit tests for Option 1 artifact storage (WebP sharded GitHub + Google Drive PPTX) and prune extensions."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import zipfile


ROOT = Path(__file__).resolve().parents[1]
STORAGE_PATH = ROOT / "automation" / "artifact_storage.py"
PRUNE_PATH = ROOT / "automation" / "prune-delivered-notebooklm.py"
SETUP_SH = ROOT / "automation" / "setup-gdrive-storage.sh"


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


storage = load_module(STORAGE_PATH, "lag_artifact_storage_test")
prune = load_module(PRUNE_PATH, "lag_prune_option1_test")


def make_proc(returncode: int = 0, stdout: str | bytes = b"", stderr: str | bytes = b""):
    out = stdout.encode("utf-8") if isinstance(stdout, str) else stdout
    err = stderr.encode("utf-8") if isinstance(stderr, str) else stderr
    return subprocess.CompletedProcess(["fake"], returncode, out, err)


def make_test_png(path: Path, width: int = 64, height: int = 48) -> None:
    """Create a real valid PNG using the repo's sharp dependency."""
    script = (
        "const sharp=require('sharp');"
        f"const buf=Buffer.alloc({width}*{height}*3);"
        "for(let i=0;i<buf.length;i++)buf[i]=(i*73+Math.floor(i/97)*31)%256;"
        f"sharp(buf,{{raw:{{width:{width},height:{height},channels:3}}}}).png().toFile({json.dumps(str(path))})"
        ".catch(e=>{console.error(e);process.exit(1)});"
    )
    proc = subprocess.run(["node", "-e", script], cwd=str(ROOT), capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"failed to generate test PNG: {proc.stderr}")


def make_test_pptx(path: Path, payload_size: int = 60_000) -> bytes:
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_STORED) as zf:
        zf.writestr("[Content_Types].xml", "<Types/>" + ("X" * payload_size))
    return path.read_bytes()


def fake_public_drive_http(file_id: str, pptx_head: bytes = b"PK\x03\x04"):
    def _http(url, timeout=90, max_bytes=None):
        if "/file/d/" in url:
            # Real public Drive viewer pages include a top-bar Sign-in URL in viewer config JSON.
            body = (
                f'<html><meta property="og:title" content="slides.pptx">'
                f'<div data-id="{file_id}" class="drive-viewer"></div>'
                f'<script>var signIn="https://accounts.google.com/ServiceLogin?service=wise";</script></html>'
            ).encode()
            return 200, url, {"content-type": "text/html"}, body
        if "export=download" in url:
            return 200, "https://drive.usercontent.google.com/download?id=" + file_id, {"content-type": "application/octet-stream"}, pptx_head
        raise AssertionError(f"unexpected URL: {url}")
    return _http


class ConvertWebPTests(unittest.TestCase):
    def test_real_sharp_conversion_preserves_dimensions_and_records_source_sha256(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            src = root / "sample.png"
            make_test_png(src, 320, 240)
            expected_src_sha = hashlib.sha256(src.read_bytes()).hexdigest()

            lossy_dst = root / "out-lossy.webp"
            meta_lossy = storage.convert_to_webp(src, lossy_dst, mode="lossy", quality=82)
            self.assertEqual((meta_lossy["width"], meta_lossy["height"]), (320, 240))
            self.assertEqual(meta_lossy["src_sha256"], expected_src_sha)
            self.assertEqual(lossy_dst.read_bytes()[:4], b"RIFF")
            self.assertEqual(lossy_dst.read_bytes()[8:12], b"WEBP")

            ll_dst = root / "out-lossless.webp"
            meta_ll = storage.convert_to_webp(src, ll_dst, mode="lossless")
            self.assertEqual((meta_ll["width"], meta_ll["height"]), (320, 240))
            self.assertEqual(meta_ll["src_sha256"], expected_src_sha)
            self.assertEqual(ll_dst.read_bytes()[8:12], b"WEBP")


class StorageConfigAndProxyTests(unittest.TestCase):
    def test_defaults_to_legacy_and_rejects_missing_explicit_config(self):
        with tempfile.TemporaryDirectory() as td:
            state = Path(td)
            with patch.dict(os.environ, {}, clear=False):
                os.environ.pop("LAG_STORAGE_CONFIG", None)
                os.environ.pop("LAG_STORAGE_MODE", None)
                cfg = storage.load_storage_config(state)
                self.assertEqual(cfg["mode"], "legacy")

            with patch.dict(os.environ, {"LAG_STORAGE_CONFIG": str(state / "does-not-exist.json")}):
                with self.assertRaises(storage.StorageError):
                    storage.load_storage_config(state)

            (state / "storage-config.json").write_text(
                json.dumps({"mode": "option1", "image_shard_limit_kb": 500000}),
                encoding="utf-8",
            )
            cfg2 = storage.load_storage_config(state)
            self.assertEqual(cfg2["mode"], "option1")
            self.assertEqual(cfg2["image_shard_limit_kb"], 500000)

    def test_proxy_env_does_not_inject_conflicting_case_when_proxy_already_set(self):
        base = {"HTTPS_PROXY": "http://127.0.0.1:9999"}
        merged = storage.proxy_env(base)
        self.assertEqual(merged, base)

    def test_setup_script_hides_rclone_token_output_and_guards_existing_folder(self):
        script = SETUP_SH.read_text(encoding="utf-8")
        self.assertIn("--no-output", script)
        self.assertIn("scope=drive.file", script)
        self.assertIn("Refusing to run 'rclone link' on a pre-existing non-empty folder", script)
        self.assertIn("load_google_desktop_oauth_json", script)
        self.assertIn("upsert_rclone_drive_oauth", script)
        self.assertIn("refresh_token", script)

    def test_desktop_oauth_json_import_and_rclone_conf_upsert_guards(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            good_json = root / "client_secret_ok.json"
            good_json.write_text(
                json.dumps({
                    "installed": {
                        "client_id": "123456-abc.apps.googleusercontent.com",
                        "client_secret": "GOCSPX-top-secret-value",
                    }
                }),
                encoding="utf-8",
            )
            cid, csec = storage.load_google_desktop_oauth_json(good_json)
            self.assertEqual(cid, "123456-abc.apps.googleusercontent.com")
            self.assertEqual(csec, "GOCSPX-top-secret-value")

            # Reject 'web' OAuth client JSON.
            web_json = root / "client_secret_web.json"
            web_json.write_text(
                json.dumps({"web": {"client_id": "123-x.apps.googleusercontent.com", "client_secret": "secret"}}),
                encoding="utf-8",
            )
            with self.assertRaises(storage.StorageError):
                storage.load_google_desktop_oauth_json(web_json)

            # Upsert preserves sibling remotes (including '%' tokens), clears stale token, enforces 0600,
            # and refuses overwriting a broad-scope remote.
            conf = root / "rclone.conf"
            conf.write_text(
                "[OtherRemote]\nType = s3\nSpecialKey = abc%20def\n\n"
                "[lag-gdrive]\ntype = drive\nscope = drive.file\ntoken = {\"access_token\":\"old\"}\n\n"
                "[broad-gdrive]\ntype = drive\nscope = drive\n",
                encoding="utf-8",
            )
            storage.upsert_rclone_drive_oauth(conf, "lag-gdrive", cid, csec)
            self.assertEqual(conf.stat().st_mode & 0o777, 0o600)
            text = conf.read_text(encoding="utf-8")
            self.assertIn("SpecialKey = abc%20def", text)
            self.assertIn("client_id = 123456-abc.apps.googleusercontent.com", text)
            self.assertIn("client_secret = GOCSPX-top-secret-value", text)
            self.assertNotIn('"access_token":"old"', text)

            with self.assertRaises(storage.StorageError):
                storage.upsert_rclone_drive_oauth(conf, "broad-gdrive", cid, csec)


class GitHubShardUploadTests(unittest.TestCase):
    def test_shard_rollover_and_auto_create_next_public_shard(self):
        calls = []

        def fake_run(cmd, input_bytes=None, timeout=120, env=None):
            calls.append(cmd)
            joined = " ".join(cmd)
            if "repos/Medill-East/LAG-Images-01" in joined:
                return make_proc(0, json.dumps({"private": False, "visibility": "public", "size": 819200, "default_branch": "main"}))
            if "repos/Medill-East/LAG-Images-02" in joined and "repo create" not in joined:
                if sum("repo create" in " ".join(c) for c in calls) == 0:
                    return make_proc(1, "", "gh: Not Found (HTTP 404)")
                return make_proc(0, json.dumps({"private": False, "visibility": "public", "size": 10, "default_branch": "main"}))
            if "repo create Medill-East/LAG-Images-02" in joined:
                return make_proc(0, "https://github.com/Medill-East/LAG-Images-02\n")
            raise AssertionError(f"unexpected command: {cmd}")

        repo, branch = storage.select_image_shard(
            {"image_repo_prefix": "Medill-East/LAG-Images-", "image_shard_limit_kb": 819200},
            extra_bytes=1024,
            run_cmd=fake_run,
        )
        self.assertEqual((repo, branch), ("Medill-East/LAG-Images-02", "main"))
        self.assertTrue(any("repo create" in " ".join(c) for c in calls))

    def test_both_images_of_one_item_always_land_in_the_same_shard_repo(self):
        """Regression for P1-4: rollover near threshold must pick ONE shard for combined image bytes."""
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            info_png = root / "infographic.png"
            map_png = root / "mindmap.png"
            slides_pptx = root / "slides.pptx"
            make_test_png(info_png, 200, 120)
            make_test_png(map_png, 200, 120)
            pptx_bytes = make_test_pptx(slides_pptx)
            pptx_md5 = hashlib.md5(pptx_bytes).hexdigest()
            file_id = "1AbCdEfGhIjKlMnOpQrStUvWxYz012345"

            uploaded_repos = []
            uploaded_raws = {}
            copied = {"done": False}
            stamps = iter(["20261224080101", "20261224080102", "20261224080103"])

            def fake_run(cmd, input_bytes=None, timeout=120, env=None):
                joined = " ".join(cmd)
                if "convert-webp.mjs" in joined:
                    return subprocess.run(cmd, capture_output=True, check=False)
                if "repos/Medill-East/LAG-Images-01" in joined and "--method PUT" not in joined:
                    # Only 2 KB left before limit_kb=100; combined images exceed 2 KB, so BOTH must go to 02!
                    return make_proc(0, json.dumps({"private": False, "visibility": "public", "size": 98, "default_branch": "main"}))
                if "repos/Medill-East/LAG-Images-02" in joined and "--method PUT" not in joined:
                    return make_proc(0, json.dumps({"private": False, "visibility": "public", "size": 5, "default_branch": "main"}))
                if "--method PUT" in joined:
                    body = json.loads(input_bytes.decode("utf-8"))
                    import base64
                    raw = base64.b64decode(body["content"])
                    endpoint = next(arg for arg in cmd if arg.startswith("repos/"))
                    parts = endpoint.split("/")
                    repo_full = f"{parts[1]}/{parts[2]}"
                    fname = parts[-1]
                    uploaded_repos.append(repo_full)
                    uploaded_raws[f"https://raw.githubusercontent.com/{repo_full}/main/{fname}"] = raw
                    return make_proc(0, json.dumps({"content": {"sha": storage.git_blob_sha1(raw)}, "commit": {"sha": "a" * 40}}))
                if cmd[1] == "lsjson":
                    if not copied["done"]:
                        return make_proc(3, "[\n", "2026/12/23 ERROR : directory not found")
                    return make_proc(0, json.dumps([{"ID": file_id, "Name": "slides.pptx", "Size": len(pptx_bytes), "Hashes": {"md5": pptx_md5}}]))
                if cmd[1] == "copyto":
                    self.assertIn("--immutable", cmd)
                    copied["done"] = True
                    return make_proc(0, "")
                if cmd[1] == "link":
                    return make_proc(0, f"https://drive.google.com/open?id={file_id}\n")
                raise AssertionError(cmd)

            def fake_http(url, timeout=120, max_bytes=None):
                if url in uploaded_raws:
                    return 200, url, {"content-type": "image/webp"}, uploaded_raws[url]
                return fake_public_drive_http(file_id)(url, timeout=timeout, max_bytes=max_bytes)

            cfg = {"image_repo_prefix": "Medill-East/LAG-Images-", "image_shard_limit_kb": 100,
                   "gdrive_remote": "lag-gdrive", "gdrive_folder": "Slides", "infographic_webp_quality": 82}
            uploads = storage.upload_option1_artifacts(
                {"infographic": info_png, "mindmap": map_png, "slides": slides_pptx},
                topic="systems",
                artifacts_dir=root / "arts",
                config=cfg,
                stamp_fn=lambda: next(stamps),
                run_cmd=fake_run,
                http_get=fake_http,
                sleep=lambda _: None,
            )
            self.assertEqual(uploaded_repos, ["Medill-East/LAG-Images-02", "Medill-East/LAG-Images-02"])
            self.assertEqual(uploads["infographic"]["repo"], uploads["mindmap"]["repo"])
            self.assertTrue(uploads["infographic"]["source_png_sha256"])
            self.assertNotIn("sha256_match", uploads["slides"])
            self.assertEqual(uploads["slides"]["integrity_method"], "gdrive-md5+size")

    def test_canonical_main_readback_failure_fails_closed_even_if_commit_url_works(self):
        with tempfile.TemporaryDirectory() as td:
            webp = Path(td) / "20261224080102-systems-infographic.webp"
            raw = b"RIFF\x00\x10\x00\x00WEBP" + (b"\x42" * 2048)
            webp.write_bytes(raw)
            expected_blob = storage.git_blob_sha1(raw)
            commit_sha = "a" * 40

            def fake_run(cmd, input_bytes=None, timeout=120, env=None):
                joined = " ".join(cmd)
                if "--method PUT" in joined:
                    return make_proc(0, json.dumps({"content": {"sha": expected_blob}, "commit": {"sha": commit_sha}}))
                return make_proc(0, json.dumps({"private": False, "visibility": "public", "size": 50, "default_branch": "main"}))

            def fake_http(url, timeout=120, max_bytes=None):
                if f"/{commit_sha}/" in url:
                    return 200, url, {}, raw
                return 404, url, {}, b"not found"

            with self.assertRaises(storage.StorageError):
                storage.upload_image_github(webp, {"image_repo_prefix": "Medill-East/LAG-Images-"}, run_cmd=fake_run, http_get=fake_http, sleep=lambda _: None)


class GoogleDriveUploadTests(unittest.TestCase):
    def test_upload_slides_gdrive_verifies_md5_link_id_and_rejects_false_positive_public_pages(self):
        with tempfile.TemporaryDirectory() as td:
            pptx = Path(td) / "20261224080105-systems-slides.pptx"
            raw = make_test_pptx(pptx)
            expected_md5 = hashlib.md5(raw).hexdigest()
            file_id = "1AbCdEfGhIjKlMnOpQrStUvWxYz012345"
            copied = {"done": False}
            link_url = {"val": f"https://drive.google.com/open?id={file_id}\n"}

            def fake_run(cmd, input_bytes=None, timeout=120, env=None):
                sub = cmd[1]
                if sub == "lsjson":
                    if not copied["done"]:
                        return make_proc(3, "[\n", "ERROR : directory not found")
                    return make_proc(0, json.dumps([{"ID": file_id, "Name": pptx.name, "Size": len(raw), "Hashes": {"md5": expected_md5}}]))
                if sub == "copyto":
                    self.assertIn("--immutable", cmd)
                    copied["done"] = True
                    return make_proc(0, "")
                if sub == "link":
                    return make_proc(0, link_url["val"])
                raise AssertionError(cmd)

            cfg = {"gdrive_remote": "lag-gdrive", "gdrive_folder": "Learn-About-Games-Slides"}
            res = storage.upload_slides_gdrive(pptx, cfg, run_cmd=fake_run, http_get=fake_public_drive_http(file_id))
            self.assertEqual(res["drive_file_id"], file_id)
            self.assertEqual(res["md5"], expected_md5)
            self.assertEqual(res["integrity_method"], "gdrive-md5+size")
            self.assertNotIn("sha256_match", res)

            # Reject HTTP 200 access-denied, login, prefix-colliding ID, foreign-host, fake confirm, or non-form HTML pages.
            for bad_http in (
                lambda u, timeout=90, max_bytes=None: (200, u, {}, f"<html>You need access {file_id} drive-viewer</html>".encode()),
                lambda u, timeout=90, max_bytes=None: (200, f"https://drive.google.com/file/d/{file_id}EXTRA/view", {}, f"<html>drive-viewer {file_id}</html>".encode()),
                lambda u, timeout=90, max_bytes=None: (200, "https://example.com/file/d/" + file_id, {}, b"<html>drive-viewer</html>"),
                lambda u, timeout=90, max_bytes=None: (200, "https://accounts.google.com/ServiceLogin", {}, b""),
                lambda u, timeout=90, max_bytes=None: (
                    (200, u, {}, f'<html><meta property="og:title" content="ok"><div class="drive-viewer">{file_id}</div></html>'.encode())
                    if "/file/d/" in u
                    else (200, "https://drive.usercontent.google.com/download", {}, f'<div id="download-form">name="confirm" value="{file_id}"</div>'.encode())
                ),
            ):
                with self.assertRaises(storage.StorageError):
                    storage.verify_gdrive_public_view(file_id, http_get=bad_http)

            # Valid Drive virus-scan <form id="download-form"> passes.
            valid_confirm_html = (
                f'<html><form id="download-form" action="https://drive.usercontent.google.com/download" method="get">'
                f'<input type="hidden" name="id" value="{file_id}">'
                f'<input type="hidden" name="confirm" value="t">'
                f'</form></html>'
            ).encode()
            confirm_res = storage.verify_gdrive_public_view(
                file_id,
                http_get=lambda u, timeout=90, max_bytes=None: (
                    (200, u, {}, f'<html><meta property="og:title" content="ok"><div class="drive-viewer">{file_id}</div></html>'.encode())
                    if "/file/d/" in u
                    else (200, "https://drive.usercontent.google.com/download?id=" + file_id, {"content-type": "text/html"}, valid_confirm_html)
                ),
            )
            self.assertEqual(confirm_res["download_probe"], "public-confirm-page")

            # Reject mismatched file ID from rclone link.
            link_url["val"] = "https://drive.google.com/open?id=9ZzYyXxWwVvUuTtSsRrQqPpOoNnMmLlKk\n"
            with self.assertRaises(storage.StorageError):
                storage.upload_slides_gdrive(pptx, cfg, run_cmd=fake_run, http_get=fake_public_drive_http(file_id))

    def test_upload_slides_gdrive_refuses_precheck_network_error_and_duplicate_names(self):
        with tempfile.TemporaryDirectory() as td:
            pptx = Path(td) / "20261224080105-systems-slides.pptx"
            make_test_pptx(pptx)
            cfg = {"gdrive_remote": "lag-gdrive", "gdrive_folder": "Slides"}

            # Network/API error (rc=1) must fail closed without calling copyto.
            with self.assertRaises(storage.StorageError):
                storage.upload_slides_gdrive(pptx, cfg, run_cmd=lambda cmd, **kw: make_proc(1, "", "dial tcp timeout"))

            # Duplicate same-named Drive files must fail closed.
            dup = json.dumps([
                {"ID": "1AbCdEfGhIjKlMnOpQrStUvWxYz012345", "Name": pptx.name, "Size": 100, "Hashes": {"md5": "0" * 32}},
                {"ID": "2AbCdEfGhIjKlMnOpQrStUvWxYz012345", "Name": pptx.name, "Size": 100, "Hashes": {"md5": "0" * 32}},
            ])
            with self.assertRaises(storage.StorageError):
                storage.upload_slides_gdrive(pptx, cfg, run_cmd=lambda cmd, **kw: make_proc(0, dup))


class PruneOption1AndOCRTests(unittest.TestCase):
    def test_ocr_slide_pngs_requires_closed_batch_matching_json_and_slide_filename(self):
        with tempfile.TemporaryDirectory() as td:
            batch = Path(td) / "batch-20261222T0740-scheduled"
            ocr = batch / "ocr-evidence"
            item_dir = ocr / "youtube-AbCdEf12345"
            item_dir.mkdir(parents=True)
            slide_png = item_dir / "slide-01.png"
            other_png = item_dir / "debug-shot.png"
            slide_png.write_bytes(b"\x89PNG\r\n\x1a\nfake")
            other_png.write_bytes(b"\x89PNG\r\n\x1a\nkeep")

            # Unclosed batch -> nothing.
            self.assertEqual(list(prune.ocr_slide_pngs(batch)), [])

            # Failed batch stop_reason -> nothing.
            (batch / "batch-report.json").write_text('{"stop_reason":"browser_unavailable"}\n', encoding="utf-8")
            (ocr / "youtube-AbCdEf12345-summary.json").write_text('{"ok":true}\n', encoding="utf-8")
            self.assertEqual(list(prune.ocr_slide_pngs(batch, delivered_resource_ids={"youtube-AbCdEf12345"})), [])

            # Healthy closed batch, but undelivered resource_id -> nothing.
            (batch / "batch-report.json").write_text('{"stop_reason":"daily_limit_reached：当日 20 次 claim 已用尽"}\n', encoding="utf-8")
            self.assertEqual(list(prune.ocr_slide_pngs(batch, delivered_resource_ids=set())), [])

            # Healthy closed batch + delivered resource_id + valid JSON -> ONLY slide-NN.png is yielded.
            found = [f for f, _ in prune.ocr_slide_pngs(batch, delivered_resource_ids={"youtube-AbCdEf12345"})]
            self.assertEqual(found, [slide_png])

    def test_duplicate_media_blocks_source_png_prune_if_remote_webp_changed_or_local_png_reexported(self):
        """Regression for P0-1: replaced remote WebP or modified local PNG must NEVER be pruned."""
        with tempfile.TemporaryDirectory() as td:
            item_dir = Path(td) / "2026-12-24T080000-item-AbCdEf12345"
            arts = item_dir / "artifacts"
            arts.mkdir(parents=True)

            raw_info = arts / "infographic.png"
            raw_map = arts / "mindmap.png"
            raw_info.write_bytes(b"\x89PNG\r\n\x1a\ninfo-source")
            raw_map.write_bytes(b"\x89PNG\r\n\x1a\nmap-source")
            info_src_sha = hashlib.sha256(raw_info.read_bytes()).hexdigest()
            map_src_sha = hashlib.sha256(raw_map.read_bytes()).hexdigest()

            webp_info = arts / "20261224080102-systems-infographic.webp"
            webp_map = arts / "20261224080103-systems-mindmap.webp"
            pptx_file = arts / "20261224080104-systems-slides.pptx"
            raw_slides = arts / "slides.pptx"
            webp_info.write_bytes(b"RIFF\x00\x00\x00\x00WEBPinfo")
            webp_map.write_bytes(b"RIFF\x00\x00\x00\x00WEBPmap")
            pptx_bytes = make_test_pptx(pptx_file)
            raw_slides.write_bytes(pptx_bytes)

            info_blob = prune.git_blob(webp_info, webp_info.stat().st_size)
            map_blob = prune.git_blob(webp_map, webp_map.stat().st_size)
            file_id = "1AbCdEfGhIjKlMnOpQrStUvWxYz012345"
            drive_url = f"https://drive.google.com/file/d/{file_id}/view"
            info_url = f"https://raw.githubusercontent.com/Medill-East/LAG-Images-01/main/{webp_info.name}"
            map_url = f"https://raw.githubusercontent.com/Medill-East/LAG-Images-01/main/{webp_map.name}"
            source_url = "https://www.youtube.com/watch?v=AbCdEf12345"

            result_payload = {
                "source": {"url": source_url},
                "artifacts": {
                    "infographic": {"url": info_url, "git_blob": info_blob, "source_png_sha256": info_src_sha},
                    "mind_map": {"url": map_url, "git_blob": map_blob, "source_png_sha256": map_src_sha},
                    "slide_deck": {"url": drive_url, "drive_file_id": file_id, "md5": hashlib.md5(pptx_bytes).hexdigest(), "bytes": len(pptx_bytes)},
                },
            }
            (item_dir / "result.json").write_text(json.dumps(result_payload), encoding="utf-8")

            key = (source_url, (info_url, map_url, drive_url))
            records = {key}
            record_proofs = {
                key: {
                    "infographic": {"url": info_url, "git_blob": info_blob, "source_png_sha256": info_src_sha},
                    "mind_map": {"url": map_url, "git_blob": map_blob, "source_png_sha256": map_src_sha},
                    "slide_deck": {"url": drive_url, "drive_file_id": file_id, "bytes": len(pptx_bytes), "md5": hashlib.md5(pptx_bytes).hexdigest()},
                }
            }
            repo_snapshots = {
                "LAG-Images-01": (
                    "b" * 40,
                    {
                        webp_info.name: (webp_info.stat().st_size, info_blob),
                        webp_map.name: (webp_map.stat().st_size, map_blob),
                    },
                )
            }
            drive_files = {file_id: {"id": file_id, "name": pptx_file.name, "size": len(pptx_bytes), "md5": hashlib.md5(pptx_bytes).hexdigest()}}

            # Case 1: Remote WebP was replaced (different git blob) -> NOTHING pruned.
            tampered_snapshots = {
                "LAG-Images-01": (
                    "c" * 40,
                    {
                        webp_info.name: (webp_info.stat().st_size, "f" * 40),
                        webp_map.name: (webp_map.stat().st_size, map_blob),
                    },
                )
            }
            self.assertEqual(
                list(prune.duplicate_media(
                    item_dir, records, None, {}, historical=False,
                    repo_snapshots=tampered_snapshots, drive_files=drive_files, record_proofs=record_proofs,
                )),
                [],
            )

            # Case 1b: Conflicting duplicate delivery records sharing the same key -> record_proofs[key] is None -> NOTHING pruned.
            self.assertEqual(
                list(prune.duplicate_media(
                    item_dir, records, None, {}, historical=False,
                    repo_snapshots=repo_snapshots, drive_files=drive_files, record_proofs={key: None},
                )),
                [],
            )

            # Case 2: Local infographic.png was re-exported (different SHA-256) -> raw infographic.png is NOT pruned.
            raw_info.write_bytes(b"\x89PNG\r\n\x1a\nre-exported-different-bytes")
            found_reexported = {
                f.name: kind for f, _, _, _, kind in prune.duplicate_media(
                    item_dir, records, None, {}, historical=False,
                    repo_snapshots=repo_snapshots, drive_files=drive_files, record_proofs=record_proofs,
                )
            }
            self.assertNotIn("infographic.png", found_reexported)
            self.assertEqual(found_reexported.get("mindmap.png"), "converted-source-png")

            # Case 3: Exact original PNG bytes restored + all 3 remote artifacts match -> all 6 files pruned.
            raw_info.write_bytes(b"\x89PNG\r\n\x1a\ninfo-source")
            found_all = {
                f.name: kind for f, _, _, _, kind in prune.duplicate_media(
                    item_dir, records, None, {}, historical=False,
                    repo_snapshots=repo_snapshots, drive_files=drive_files, record_proofs=record_proofs,
                )
            }
            self.assertEqual(
                found_all,
                {
                    webp_info.name: "artifact",
                    webp_map.name: "artifact",
                    pptx_file.name: "artifact",
                    raw_slides.name: "artifact",
                    "infographic.png": "converted-source-png",
                    "mindmap.png": "converted-source-png",
                },
            )


if __name__ == "__main__":
    unittest.main()
