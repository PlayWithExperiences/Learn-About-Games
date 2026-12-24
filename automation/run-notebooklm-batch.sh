#!/usr/bin/env bash
# Drive the NotebookLM resource queue: take preflight candidates one at a time and run
# each through automation/run-notebooklm-item.py until the daily claim limit is reached
# or no unprocessed candidate remains.
#
# Serial by design (the contract is concurrency 1, auto-retry 0). Each item's own
# failures are recorded by the item runner through the producer's `fail`; the driver
# then moves to the next distinct candidate rather than retrying the same one.
#
# The page degrades on long runs: measured 2026-11-23 and 2026-11-24, after roughly a dozen
# items the Studio panel stops rendering (cards=0) and every later artifact read fails while
# still consuming a claim. The driver therefore reopens the browser every LAG_RESTART_EVERY
# items (default 6, measured safe) and checks that the panel renders again before continuing.
#
# Usage: run-notebooklm-batch.sh [max-items]
set -uo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
STATE_DIR="${LAG_NOTEBOOKLM_STATE_DIR:-$HOME/.local/state/learn-about-games/notebooklm-daily}"
INBOX="${LAG_AI_MENTOR_ROOT:-/Users/haodong/Documents/GitHub/AI-Life-Mentor}/notebooklm-resources"
MAX_ITEMS="${1:-20}"
LOG_DIR="$STATE_DIR/runs"
mkdir -p "$LOG_DIR"

processed=0
BROWSER_DIR="$ROOT/automation/browser"
PROFILE="${LAG_BROWSER_PROFILE:-$HOME/.local/state/learn-about-games/browser-profile}"
CDP_PORT="${LAG_CDP_PORT:-9223}"
RESTART_EVERY="${LAG_RESTART_EVERY:-6}"
CONTROL_PLANE_FILE="${PWE_CONTROL_PLANE_PATH:-$HOME/.local/share/pwe-harness/control-plane.json}"

control_plane_mode() {
  [[ -f "$CONTROL_PLANE_FILE" ]] || { echo "standard"; return 0; }
  python3 -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d.get("mode","standard"))' "$CONTROL_PLANE_FILE" 2>/dev/null || echo "standard"
}

cleanup_browser() {
  if [[ "${LAG_KEEP_BROWSER:-0}" == "1" ]]; then
    return 0
  fi
  if cdp_up || pgrep -f "user-data-dir=$PROFILE" >/dev/null 2>&1; then
    echo "BROWSER_CLEANUP $(date '+%H:%M:%S') closing dedicated profile=$PROFILE"
    pkill -TERM -f "automation/browser/launch.cjs" >/dev/null 2>&1 || true
    pkill -TERM -f "user-data-dir=$PROFILE" >/dev/null 2>&1 || true
    sleep 2
    pkill -KILL -f "user-data-dir=$PROFILE" >/dev/null 2>&1 || true
  fi
}

trap cleanup_browser EXIT INT TERM

cdp_up() { curl --silent --max-time 2 "http://127.0.0.1:$CDP_PORT/json/version" >/dev/null 2>&1; }

wait_cdp_up() {  # $1 = seconds to wait
  local deadline=$(( $(date +%s) + $1 ))
  while [[ "$(date +%s)" -lt "$deadline" ]]; do cdp_up && return 0; sleep 1; done
  return 1
}

studio_renders() {  # assert the Studio UI is mounted on the real notebook page, not just that the port is open
  # 2026-11-28: the freshly rotated notebook had zero cards, so the old "at least one artifact"
  # test could never pass and every run stopped at browser_unavailable before the first claim.
  # Readiness is the mounted panel with its create controls (plus the separate chat probe);
  # an empty card list is expected on a new notebook, a missing panel is the real failure.
  local out
  # nblm-studio-list exits 1 when the card list is empty, so its exit code says "no cards",
  # not "browser broken"; read the JSON and let the panel state decide instead.
  out=$(LAG_CDP_PORT="$CDP_PORT" node "$BROWSER_DIR/nblm-studio-list.cjs" --json 2>/dev/null || true)
  [[ -n "$out" ]] || return 1
  printf '%s' "$out" | python3 -c 'import sys,json; d=json.load(sys.stdin); sys.exit(0 if (d.get("panel") and (d.get("createButtons") or 0)>0) or (d.get("artifacts") or []) else 1)' 2>/dev/null
}

open_browser() {
  local url="${1:-}"
  LAG_BROWSER_PROFILE="$PROFILE" LAG_CDP_PORT="$CDP_PORT" \
    nohup node "$BROWSER_DIR/launch.cjs" $url >/dev/null 2>&1 &
  wait_cdp_up 90 || { echo "BROWSER_UP_TIMEOUT port=$CDP_PORT"; return 1; }
  local tries=0
  while [[ "$tries" -lt 6 ]]; do
    sleep 5
    studio_renders && { echo "BROWSER_RENDER_OK port=$CDP_PORT"; return 0; }
    tries=$(( tries + 1 ))
  done
  echo "BROWSER_RENDER_FAILED port=$CDP_PORT (Studio panel not rendering after 6 checks)"
  return 1
}

restart_browser() {
  echo "BROWSER_RESTART $(date '+%H:%M:%S') after ${processed:-0} items"
  pkill -f "user-data-dir=$PROFILE" >/dev/null 2>&1
  local deadline=$(( $(date +%s) + 30 ))
  while [[ "$(date +%s)" -lt "$deadline" ]]; do cdp_up || break; sleep 1; done
  cdp_up && { echo "BROWSER_RESTART_FAILED port still open"; return 1; }
  open_browser "$NOTEBOOK_URL" || return 1
  echo "BROWSER_RESTART_OK $(date '+%H:%M:%S')"
  return 0
}

NOTEBOOK_URL="${LAG_NOTEBOOK_URL:-$(python3 - "$ROOT" <<'PYNOTE'
import importlib.util, sys
from pathlib import Path
spec = importlib.util.spec_from_file_location("item_runner", Path(sys.argv[1]) / "automation" / "run-notebooklm-item.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
print(mod.NOTEBOOK_URL)
PYNOTE
)}"

# A stuck stage (2026-12-04: isolate-source failed 13 times in a row) must stop the batch
# instead of spending the remaining daily claims on the same broken step.
#
# 2026-12-24: the streak must survive driver invocations. A pre-claim Studio block makes
# this script exit (rc=3 from the item runner); the next supervisor round used to start
# again with a fresh fail_streak=0, so 8 export failures in one day never tripped the guard.
# Persist today's stage/count in STATE_DIR and load it on start; a different Beijing day
# resets it. This is metadata only (date, stage, count), never source text or credentials.
STOP_AFTER_REPEATED_FAILS="${LAG_STOP_AFTER_REPEATED_FAILS:-3}"
STREAK_FILE="${LAG_FAIL_STREAK_FILE:-$STATE_DIR/batch-fail-streak.json}"
RUN_DAY="$(TZ=Asia/Shanghai date '+%Y-%m-%d')"
fail_stage=""
fail_streak=0
if streak_state=$(python3 "$ROOT/automation/fail_streak.py" state --file "$STREAK_FILE" --day "$RUN_DAY" 2>/dev/null); then
  read -r saved_stage saved_count <<< "$streak_state" || true
  if [[ "${saved_count:-}" =~ ^[0-9]+$ ]]; then
    fail_streak="$saved_count"
  fi
  if [[ -n "${saved_stage:-}" && "$saved_stage" != "-" ]]; then
    fail_stage="$saved_stage"
  fi
fi
save_fail_streak() {
  python3 "$ROOT/automation/fail_streak.py" write --file "$STREAK_FILE" --day "$RUN_DAY" \
    --stage "$fail_stage" --count "$fail_streak" \
    || echo "WARN fail_streak_persist_failed (guard continues in memory)"
}

# Snapshot storage mode once per batch so activating Option 1 mid-batch never mixes storage backends.
if [[ -z "${LAG_STORAGE_MODE:-}" ]]; then
  if ! LAG_STORAGE_MODE="$(python3 - "$ROOT" "$STATE_DIR" <<'PYMODE'
import sys
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / "automation"))
import artifact_storage
print(artifact_storage.load_storage_config(Path(sys.argv[2]))["mode"])
PYMODE
)"; then
    echo "BATCH_STOP storage_config_error"
    exit 2
  fi
fi
if [[ "$LAG_STORAGE_MODE" != "legacy" && "$LAG_STORAGE_MODE" != "option1" ]]; then
  echo "BATCH_STOP storage_config_invalid mode=$LAG_STORAGE_MODE"
  exit 2
fi
export LAG_STORAGE_MODE

echo "BATCH_START $(date '+%Y-%m-%dT%H:%M:%S%z') max_items=$MAX_ITEMS restart_every=$RESTART_EVERY stop_after_repeated_fails=$STOP_AFTER_REPEATED_FAILS storage_mode=$LAG_STORAGE_MODE"

cp_mode="$(control_plane_mode)"
if [[ "$cp_mode" == "paused" || "$cp_mode" == "quiet" ]]; then
  echo "BATCH_STOP control_plane_mode=$cp_mode"
  exit 0
fi

if [[ "$STOP_AFTER_REPEATED_FAILS" =~ ^[0-9]+$ && "$fail_streak" =~ ^[0-9]+$ ]] \
   && [[ "$STOP_AFTER_REPEATED_FAILS" -gt 0 && "$fail_streak" -ge "$STOP_AFTER_REPEATED_FAILS" ]]; then
  echo "BATCH_STOP repeated_stage_failure stage=$fail_stage count=$fail_streak (persisted)"
  exit 0
fi

# Reuse only a browser that really shows the notebook and renders the panel. A leftover Chrome
# from an earlier run answers on the CDP port with no notebook page, which used to make the
# first item fail as "deck_unavailable" without any claim.
if cdp_up && studio_renders; then
  echo "BROWSER_REUSE port=$CDP_PORT"
else
  if cdp_up; then echo "BROWSER_STALE (no rendering notebook page), reopening"; fi
  restart_browser || open_browser "$NOTEBOOK_URL" || { echo "BATCH_STOP browser_unavailable"; exit 3; }
fi

while [[ "$processed" -lt "$MAX_ITEMS" ]]; do
  cp_mode="$(control_plane_mode)"
  if [[ "$cp_mode" == "paused" || "$cp_mode" == "quiet" ]]; then
    echo "BATCH_STOP control_plane_mode=$cp_mode"
    break
  fi
  preflight=$(python3 "$ROOT/scripts/notebooklm_producer.py" preflight \
      --catalog "$ROOT/src/data/resources.json" --inbox "$INBOX" \
      --state-dir "$STATE_DIR" --limit 1 2>&1)
  status=$(printf '%s' "$preflight" | python3 -c 'import sys,json; print(json.load(sys.stdin)["status"])' 2>/dev/null || echo "preflight_error")

  if [[ "$status" != "ready_to_claim" ]]; then
    echo "BATCH_STOP status=$status"
    printf '%s\n' "$preflight" | tail -20
    break
  fi

  rid=$(printf '%s' "$preflight" | python3 -c 'import sys,json; print(json.load(sys.stdin)["candidate"]["resource_id"])')
  title=$(printf '%s' "$preflight" | python3 -c 'import sys,json; print(json.load(sys.stdin)["candidate"]["title"])')
  echo "=== ITEM $((processed + 1)): $rid | $title | $(date '+%H:%M:%S')"

  log="$LOG_DIR/batch-$(date '+%Y%m%dT%H%M%S')-$rid.log"
  python3 "$ROOT/automation/run-notebooklm-item.py" --resource-id "$rid" --state-dir "$STATE_DIR" 2>&1 | tee "$log"
  rc=${PIPESTATUS[0]}
  echo "=== ITEM $rid finished rc=$rc ($(date '+%H:%M:%S'))"

  if [[ "$rc" == "3" ]]; then
    # rc=3 means the item stopped before spending a claim on a run-level block. Name the
    # block from the runner's own marker: on 2026-12-11 an unreadable Studio panel was
    # reported as "deck_unavailable", which sent the next investigation after the wrong
    # subsystem.
    block=$(grep -oE 'ITEM_BLOCKED_[A-Z]+' "$log" 2>/dev/null | tail -1)
    case "$block" in
      ITEM_BLOCKED_DECK) echo "BATCH_STOP deck_unavailable (no claim consumed)" ;;
      ITEM_BLOCKED_STUDIO) echo "BATCH_STOP studio_unavailable (no claim consumed)" ;;
      ITEM_BLOCKED_CHAT) echo "BATCH_STOP chat_unavailable (no claim consumed)" ;;
      *) echo "BATCH_STOP blocked_before_claim marker=${block:-none} (no claim consumed)" ;;
    esac
    break
  fi

  processed=$((processed + 1))

  item_stage=$(grep -o 'ITEM_FAIL stage=[a-z-]*' "$log" 2>/dev/null | tail -1 | cut -d= -f2)
  if [[ -n "$item_stage" ]]; then
    if [[ "$item_stage" == "$fail_stage" ]]; then
      fail_streak=$(( fail_streak + 1 ))
    else
      fail_stage="$item_stage"
      fail_streak=1
    fi
    save_fail_streak
    echo "FAIL_STREAK stage=$item_stage count=$fail_streak"
    if [[ "$fail_streak" -ge "$STOP_AFTER_REPEATED_FAILS" ]]; then
      echo "BATCH_STOP repeated_stage_failure stage=$item_stage count=$fail_streak"
      break
    fi
  else
    fail_stage=""
    fail_streak=0
    save_fail_streak
  fi

  if [[ "$processed" -lt "$MAX_ITEMS" && $(( processed % RESTART_EVERY )) -eq 0 ]]; then
    if ! restart_browser; then
      echo "BATCH_STOP browser_restart_failed (panel did not come back)"
      break
    fi
  fi

  sleep 5
done

echo "BATCH_END processed=$processed at $(date '+%Y-%m-%dT%H:%M:%S%z')"
