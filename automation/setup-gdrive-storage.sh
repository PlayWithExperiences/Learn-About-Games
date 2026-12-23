#!/usr/bin/env bash
# One-time interactive setup for Option 1 storage:
#   - Verifies/creates public GitHub WebP image shard repo Medill-East/LAG-Images-01 (default branch: main)
#   - Authorizes a least-privilege rclone Google Drive remote (`scope=drive.file`, `--no-output` to never echo tokens)
#   - Creates & shares a dedicated `Learn-About-Games-Slides` folder on Google Drive (refusing to share pre-existing non-empty folders)
#   - Runs a real end-to-end PPTX probe upload (MD5 + `rclone link` ID + unauthenticated HTTP 200 viewer & download probe + cleanup)
#   - Activates `~/.local/state/learn-about-games/notebooklm-daily/storage-config.json`
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
STATE_DIR="${LAG_NOTEBOOKLM_STATE_DIR:-$HOME/.local/state/learn-about-games/notebooklm-daily}"
CONFIG_FILE="$STATE_DIR/storage-config.json"
REMOTE="${LAG_GDRIVE_REMOTE:-lag-gdrive}"
FOLDER="${LAG_GDRIVE_FOLDER:-Learn-About-Games-Slides}"
IMAGE_PREFIX="${LAG_IMAGE_REPO_PREFIX:-Medill-East/LAG-Images-}"
SHARD_LIMIT_KB="${LAG_IMAGE_SHARD_LIMIT_KB:-819200}"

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
REMOTES="$("$RCLONE" listremotes)"
if printf '%s\n' "$REMOTES" | grep -qx "${REMOTE}:"; then
  echo "Remote ${REMOTE}: already exists; verifying backend type and drive.file scope without printing secrets..."
  python3 - "$RCLONE" "$REMOTE" <<'PY'
import json, subprocess, sys
out = subprocess.check_output([sys.argv[1], "config", "dump"], text=True)
cfg = json.loads(out).get(sys.argv[2])
if not isinstance(cfg, dict) or cfg.get("type") != "drive" or cfg.get("scope") != "drive.file":
    raise SystemExit(
        f"ERROR: existing remote {sys.argv[2]!r} must have type='drive' and scope='drive.file' "
        f"(got type={cfg.get('type') if isinstance(cfg, dict) else None!r}, scope={cfg.get('scope') if isinstance(cfg, dict) else None!r}). "
        "Refusing to reuse an unverified or broad-scope remote."
    )
print(f"Verified existing remote {sys.argv[2]!r}: type=drive, scope=drive.file")
PY
else
  echo "Browser will open Google sign-in. Choose your Google Drive account and approve 'drive.file' access."
  "$RCLONE" config create "$REMOTE" drive scope=drive.file --no-output
fi

RCLONE_CONF="$("$RCLONE" config file | tail -n 1)"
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
