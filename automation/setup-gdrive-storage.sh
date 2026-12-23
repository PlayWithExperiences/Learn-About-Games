#!/usr/bin/env bash
# One-time interactive setup for Option 1 storage:
#   - Verifies/creates public GitHub WebP image shard repo Medill-East/LAG-Images-01 (default branch: main)
#   - Authorizes a least-privilege rclone Google Drive remote (`scope=drive.file`, `--no-output` to never echo tokens)
#     with optional custom Google Cloud Desktop OAuth JSON (avoids rclone shared client 403 rate_limit_exceeded)
#   - Creates & shares a dedicated `Learn-About-Games-Slides` folder on Google Drive (refusing to share pre-existing non-empty folders)
#   - Runs a real end-to-end PPTX probe upload (MD5 + `rclone link` ID + unauthenticated HTTP 200 viewer & download probe + cleanup)
#   - Activates `~/.local/state/learn-about-games/notebooklm-daily/storage-config.json`
#
# Usage:
#   bash setup-gdrive-storage.sh [/path/to/client_secret_....json]
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
STATE_DIR="${LAG_NOTEBOOKLM_STATE_DIR:-$HOME/.local/state/learn-about-games/notebooklm-daily}"
CONFIG_FILE="$STATE_DIR/storage-config.json"
REMOTE="${LAG_GDRIVE_REMOTE:-lag-gdrive}"
FOLDER="${LAG_GDRIVE_FOLDER:-Learn-About-Games-Slides}"
IMAGE_PREFIX="${LAG_IMAGE_REPO_PREFIX:-Medill-East/LAG-Images-}"
SHARD_LIMIT_KB="${LAG_IMAGE_SHARD_LIMIT_KB:-819200}"
OAUTH_JSON_INPUT="${1:-${LAG_GDRIVE_OAUTH_JSON:-}}"

RCLONE="${LAG_RCLONE_BIN:-$(command -v rclone || echo /opt/homebrew/bin/rclone)}"
GH="${LAG_GH_BIN:-$(command -v gh || echo /opt/homebrew/bin/gh)}"

if [[ ! -x "$RCLONE" ]]; then
  echo "ERROR: rclone not found. Install via: brew install rclone" >&2
  exit 1
fi
if [[ ! -x "$GH" ]]; then
  echo "ERROR: gh CLI not found." >&2
  exit 1
fi

# Inherit macOS loopback proxy only when no proxy env vars are set at all.
if [[ -z "${HTTP_PROXY:-}${HTTPS_PROXY:-}${http_proxy:-}${https_proxy:-}" ]]; then
  SYS_PROXY="$(python3 -c 'import urllib.request, re; p=urllib.request.getproxies().get("https") or urllib.request.getproxies().get("http") or ""; print(p.rstrip("/") if re.fullmatch(r"http://(?:127\.0\.0\.1|localhost):[0-9]{2,5}/?", p) else "")')"
  if [[ -n "$SYS_PROXY" ]]; then
    export HTTP_PROXY="$SYS_PROXY" HTTPS_PROXY="$SYS_PROXY" http_proxy="$SYS_PROXY" https_proxy="$SYS_PROXY"
    echo "Using system loopback proxy: $SYS_PROXY"
  fi
fi

echo "=== 1. Ensuring public GitHub WebP shard repo (${IMAGE_PREFIX}01) ==="
python3 - "$ROOT" "$IMAGE_PREFIX" "$SHARD_LIMIT_KB" <<'PY'
import sys
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / "automation"))
import artifact_storage as st
repo, branch = st.select_image_shard({"image_repo_prefix": sys.argv[2], "image_shard_limit_kb": int(sys.argv[3])})
if branch != "main":
    raise SystemExit(f"ERROR: shard repo {repo} default branch must be 'main', got {branch!r}")
print(f"Active WebP image shard ready: {repo} ({branch})")
PY

echo "=== 2. Authorizing least-privilege rclone Google Drive remote ($REMOTE, scope=drive.file) ==="
RCLONE_CONF="$("$RCLONE" config file | tail -n 1)"

REMOTE_STATE="$(python3 - "$RCLONE" "$REMOTE" <<'PY'
import json, subprocess, sys
rclone, remote = sys.argv[1:3]
out = subprocess.check_output([rclone, "config", "dump"], text=True)
cfg = json.loads(out).get(remote)
if cfg is None:
    print("ABSENT")
    raise SystemExit(0)
if not isinstance(cfg, dict) or cfg.get("type") != "drive" or cfg.get("scope") != "drive.file":
    raise SystemExit(
        f"ERROR: existing remote {remote!r} must have type='drive' and scope='drive.file' "
        f"(got type={cfg.get('type') if isinstance(cfg, dict) else None!r}, scope={cfg.get('scope') if isinstance(cfg, dict) else None!r}). "
        "Refusing to reuse an unverified or broad-scope remote."
    )
raw_token = str(cfg.get("token") or "").strip()
has_token = False
if raw_token:
    try:
        tok = json.loads(raw_token)
        has_token = isinstance(tok, dict) and bool(tok.get("access_token")) and bool(tok.get("refresh_token"))
    except json.JSONDecodeError:
        has_token = False
has_client = bool(str(cfg.get("client_id") or "").strip()) and bool(str(cfg.get("client_secret") or "").strip())
if has_token:
    print("READY_CUSTOM" if has_client else "READY_SHARED")
else:
    print("INCOMPLETE_CUSTOM" if has_client else "INCOMPLETE_SHARED")
PY
)"

if [[ -z "$OAUTH_JSON_INPUT" && ( "$REMOTE_STATE" == "ABSENT" || "$REMOTE_STATE" == "INCOMPLETE_SHARED" ) && -t 0 ]]; then
  echo "Tip: rclone's shared OAuth client often hits Google 403 rate_limit_exceeded."
  echo "Paste or drag your Google Cloud Desktop OAuth JSON path (e.g. ~/Downloads/client_secret_....json),"
  printf "or press Enter to try rclone's shared client: "
  read -r OAUTH_JSON_INPUT || true
fi

if [[ -n "$OAUTH_JSON_INPUT" ]]; then
  python3 - "$ROOT" "$RCLONE_CONF" "$REMOTE" "$OAUTH_JSON_INPUT" <<'PY'
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / "automation"))
import artifact_storage as st

raw = sys.argv[4].strip()
if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in ("'", '"'):
    raw = raw[1:-1]
# Unescape Finder drag-and-drop backslash-escaped spaces/chars when unquoted.
raw = re.sub(r"\\([ ()\[\]])", r"\1", raw)
json_path = Path(raw).expanduser()
client_id, client_secret = st.load_google_desktop_oauth_json(json_path)
st.upsert_rclone_drive_oauth(Path(sys.argv[2]), sys.argv[3], client_id, client_secret)
tail = client_id[-36:] if len(client_id) > 36 else client_id
print(f"Loaded custom Desktop OAuth client_id (...{tail}) into rclone.conf (mode 0600).")
PY
  REMOTE_STATE="INCOMPLETE_CUSTOM"
fi

if [[ "$REMOTE_STATE" == "READY_CUSTOM" || "$REMOTE_STATE" == "READY_SHARED" ]]; then
  echo "Verified existing remote ${REMOTE}: type=drive, scope=drive.file, token=present ($REMOTE_STATE)"
else
  # Fail fast with an actionable message if a previous rclone OAuth callback is still holding port 53682.
  python3 - <<'PY'
import socket
s = socket.socket()
try:
    busy = s.connect_ex(("127.0.0.1", 53682)) == 0
finally:
    s.close()
if busy:
    raise SystemExit(
        "ERROR: localhost:53682 is already in use by an earlier rclone OAuth process.\n"
        "Press Ctrl+C in the previous terminal (or stop the old rclone process) and run this script again."
    )
PY
  echo "Browser will open Google sign-in. Choose your Google Drive account and approve 'drive.file' access."
  if [[ "$REMOTE_STATE" == "ABSENT" ]]; then
    "$RCLONE" config create "$REMOTE" drive scope=drive.file --no-output
  else
    "$RCLONE" config update "$REMOTE" scope=drive.file config_refresh_token=true --no-output
  fi

  python3 - "$RCLONE" "$REMOTE" <<'PY'
import json, subprocess, sys
rclone, remote = sys.argv[1:3]
out = subprocess.check_output([rclone, "config", "dump"], text=True)
cfg = json.loads(out).get(remote)
if not isinstance(cfg, dict) or cfg.get("type") != "drive" or cfg.get("scope") != "drive.file":
    raise SystemExit(f"ERROR: remote {remote!r} failed post-auth type/scope check.")
raw_token = str(cfg.get("token") or "").strip()
try:
    tok = json.loads(raw_token) if raw_token else {}
except json.JSONDecodeError:
    tok = {}
if not isinstance(tok, dict) or not tok.get("access_token") or not tok.get("refresh_token"):
    raise SystemExit(
        f"ERROR: remote {remote!r} did not receive a complete OAuth token (access_token + refresh_token). "
        "Re-run with your own Google Cloud Desktop OAuth JSON if Google returned 403 rate_limit_exceeded."
    )
print(f"Verified newly authorized remote {remote!r}: type=drive, scope=drive.file, refresh_token=present")
PY
fi

if [[ -f "$RCLONE_CONF" ]]; then
  chmod 600 "$RCLONE_CONF"
fi

echo "=== 3. Creating & safely sharing Google Drive folder ($REMOTE:$FOLDER) ==="
FOLDER_INFO="$(python3 - "$RCLONE" "$REMOTE" "$FOLDER" "$CONFIG_FILE" <<'PY'
import json, subprocess, sys
from pathlib import Path

rclone, remote, folder, config_file = sys.argv[1:5]
parent_proc = subprocess.run([rclone, "lsjson", "--dirs-only", f"{remote}:"], capture_output=True, text=True, check=True)
matches = [d for d in json.loads(parent_proc.stdout) if d.get("Name") == folder]
if len(matches) > 1:
    raise SystemExit(f"ERROR: multiple Drive folders named {folder!r} on {remote}:; refusing to guess.")
if len(matches) == 0:
    print("ABSENT:")
    raise SystemExit(0)

folder_id = str(matches[0].get("ID") or "").strip()
if not folder_id:
    raise SystemExit(f"ERROR: folder {folder!r} on {remote}: returned empty ID")

proc = subprocess.run([rclone, "lsjson", "--drive-root-folder-id", folder_id, f"{remote}:"], capture_output=True, text=True, check=True)
items = json.loads(proc.stdout)
if len(items) == 0:
    print(f"EMPTY:{folder_id}")
    raise SystemExit(0)

cfg_path = Path(config_file)
if not cfg_path.is_file():
    raise SystemExit(f"ERROR: {remote}:{folder} (id={folder_id}) already has {len(items)} item(s) and no prior storage-config.json. Refusing to publicly share.")
cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
expected_id = cfg.get("gdrive_folder_id")
if cfg.get("gdrive_remote") != remote or cfg.get("gdrive_folder") != folder or not expected_id or folder_id != expected_id:
    raise SystemExit(
        f"ERROR: {remote}:{folder} (id={folder_id}) has {len(items)} item(s) and does not match pinned storage-config.json folder ownership. "
        "Refusing to run 'rclone link' on a pre-existing non-empty folder."
    )
print(f"OWNED_NONEMPTY:{folder_id}")
PY
)"

FOLDER_STATUS="${FOLDER_INFO%%:*}"
FOLDER_ID="${FOLDER_INFO#*:}"

if [[ "$FOLDER_STATUS" == "ABSENT" ]]; then
  "$RCLONE" mkdir "${REMOTE}:${FOLDER}"
  FOLDER_ID="$(python3 - "$RCLONE" "$REMOTE" "$FOLDER" <<'PY'
import json, subprocess, sys
rclone, remote, folder = sys.argv[1:4]
out = subprocess.check_output([rclone, "lsjson", "--dirs-only", f"{remote}:"], text=True)
matches = [d for d in json.loads(out) if d.get("Name") == folder]
if len(matches) != 1 or not matches[0].get("ID"):
    raise SystemExit(f"ERROR: expected exactly one newly created folder {folder!r} on {remote}:, found {len(matches)}")
print(matches[0]["ID"])
PY
)"
fi

# Pin link creation directly to the exact verified FOLDER_ID so a renamed/replaced folder cannot be shared.
FOLDER_LINK="$("$RCLONE" link --drive-root-folder-id "$FOLDER_ID" "${REMOTE}:")"
python3 - "$ROOT" "$FOLDER_LINK" "$FOLDER_ID" <<'PY'
import sys
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / "automation"))
import artifact_storage as st
linked_id = st._extract_drive_id_from_link(sys.argv[2])
if linked_id != sys.argv[3]:
    raise SystemExit(f"ERROR: rclone link returned unexpected folder ID {linked_id!r} != {sys.argv[3]!r}")
PY
echo "Public Drive folder link: $FOLDER_LINK (id=$FOLDER_ID)"

echo "=== 4. Running live end-to-end PPTX probe upload + MD5 + anonymous viewer & download check ==="
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT
PROBE_FILE="$TMP_DIR/$(date '+%Y%m%d%H%M%S')-probe-slides.pptx"
python3 - "$PROBE_FILE" <<'PY'
import sys, zipfile
# Minimal valid OOXML PPTX skeleton padded past the 50 KB production size guard.
with zipfile.ZipFile(sys.argv[1], "w", compression=zipfile.ZIP_STORED) as zf:
    zf.writestr(
        "[Content_Types].xml",
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>'
        '</Types>',
    )
    zf.writestr(
        "_rels/.rels",
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>'
        '</Relationships>',
    )
    zf.writestr(
        "ppt/presentation.xml",
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<p:presentation xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"/>'
        + ("<!-- " + " " * 60000 + " -->"),
    )
PY

python3 - "$ROOT" "$PROBE_FILE" "$REMOTE" "$FOLDER" <<'PY'
import sys
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / "automation"))
import artifact_storage as st
cfg = {"gdrive_remote": sys.argv[3], "gdrive_folder": sys.argv[4]}
res = st.upload_slides_gdrive(Path(sys.argv[2]), cfg)
print("Probe upload verified:", res["url"], "md5=", res["md5"], "http=", res["http_status"], "probe=", res["download_probe"])
PY

"$RCLONE" deletefile "${REMOTE}:${FOLDER}/$(basename "$PROBE_FILE")"
echo "Cleaned up probe file from Google Drive."

echo "=== 5. Activating Option 1 storage config ($CONFIG_FILE) ==="
mkdir -p "$STATE_DIR"
python3 - "$CONFIG_FILE" "$IMAGE_PREFIX" "$SHARD_LIMIT_KB" "$REMOTE" "$FOLDER" "$FOLDER_ID" "$FOLDER_LINK" <<'PY'
import json, os, sys
from pathlib import Path
cfg = {
    "mode": "option1",
    "image_repo_prefix": sys.argv[2],
    "image_shard_limit_kb": int(sys.argv[3]),
    "gdrive_remote": sys.argv[4],
    "gdrive_folder": sys.argv[5],
    "gdrive_folder_id": sys.argv[6],
    "gdrive_folder_url": sys.argv[7],
    "infographic_webp_quality": 82,
}
target = Path(sys.argv[1])
tmp = target.with_suffix(".json.tmp")
tmp.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
os.chmod(tmp, 0o600)
os.replace(tmp, target)
print("Activated:", target)
PY

echo "DONE: Option 1 storage is live for future LAG collection runs."
