#!/bin/zsh
set -euo pipefail

usage() {
  echo "用法：$0 --resource-file /absolute/path/to/notebooklm-resources/YYYY-MMDD-HHMM-topic.json" >&2
  exit 2
}

resource_file=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --resource-file)
      [[ $# -ge 2 ]] || usage
      resource_file="$2"
      shift 2
      ;;
    *)
      usage
      ;;
  esac
done
[[ -n "$resource_file" ]] || usage

ai_root="${LAG_AI_MENTOR_ROOT:-/Users/haodong/Documents/GitHub/AI-Life-Mentor}"
inbox_dir="$ai_root/notebooklm-resources"
[[ -d "$inbox_dir" ]] || { echo "AI-Life-Mentor inbox 不存在：$inbox_dir" >&2; exit 1; }
[[ -f "$resource_file" ]] || { echo "资源 JSON 不存在：$resource_file" >&2; exit 1; }

resource_dir="$(cd "$(dirname "$resource_file")" && pwd)"
resource_name="$(basename "$resource_file")"
inbox_real="$(cd "$inbox_dir" && pwd)"
resource_real="$resource_dir/$resource_name"
case "$resource_real" in
  "$inbox_real"/*.json) ;;
  *) echo "拒绝推送 inbox 之外的文件：$resource_real" >&2; exit 1 ;;
esac

resource_id="$(python3 - "$resource_real" <<'PY'
import json
import sys
from pathlib import Path

path = Path(sys.argv[1])
try:
    value = json.loads(path.read_text(encoding="utf-8"))
except (OSError, json.JSONDecodeError) as exc:
    raise SystemExit(f"资源 JSON 不可读：{path}：{exc}")
if not isinstance(value, dict):
    raise SystemExit("资源 JSON 必须是对象")
if value.get("producer_status") != "ready":
    raise SystemExit("只有 producer_status=ready 的资源可以推送")
resource_id = value.get("resource_id")
if not isinstance(resource_id, str) or not resource_id.strip():
    raise SystemExit("资源缺少 resource_id")
for key in ("content_summary", "boundary", "artifacts", "source"):
    if not value.get(key):
        raise SystemExit(f"资源缺少必填字段：{key}")
print(resource_id)
PY
)"

branch="$(git -C "$ai_root" branch --show-current)"
[[ "$branch" == "main" ]] || { echo "拒绝从非 main 分支推送：$branch" >&2; exit 1; }
git -C "$ai_root" remote get-url origin >/dev/null

relative_path="${resource_real#"$ai_root/"}"
dirty_index=false
if ! git -C "$ai_root" diff --cached --quiet; then
  dirty_index=true
  echo "AI-Life-Mentor 主工作区已有其他会话的暂存改动，改用隔离临时工作树仅交付目标资源（不触碰主暂存区）" >&2
fi

if [[ "$dirty_index" != true ]]; then
  tracked_path="$(git -C "$ai_root" ls-tree -r --name-only HEAD -- "$relative_path")"
  resource_already_committed=false
  if [[ "$tracked_path" == "$relative_path" ]] && git -C "$ai_root" diff --quiet HEAD -- "$relative_path"; then
    resource_already_committed=true
  else
    git -C "$ai_root" add -- "$relative_path"
    staged_paths="$(git -C "$ai_root" diff --cached --name-only)"
    if [[ "$staged_paths" != "$relative_path" ]]; then
      git -C "$ai_root" reset -- "$relative_path" >/dev/null
      echo "暂存文件不是单一目标资源，已停止：$staged_paths" >&2
      exit 1
    fi
  fi

  if [[ "$resource_already_committed" != true ]]; then
    git -C "$ai_root" commit -m "feat: publish NotebookLM resource $resource_id"
  fi
fi
# The inbox remote also receives other writers (site pipeline, other sessions), so a push can
# be rejected even though this commit is fine. Retry once on top of the remote: rebase the
# single-resource commit, re-check that the commit still touches exactly that one file, push.
#
# When other sessions also left unpushed commits in this shared worktree, the range cannot be
# pushed without publishing their work (2026-11-28). Then deliver this one file from a
# throwaway worktree based on origin/main: only this round's inbox JSON is published, nobody
# else's commit is pushed or rewritten, and the shared worktree is not touched.
deliver_in_clean_worktree() {
  # NB: zsh ties the array `path` to PATH, so a local variable named `path` would empty
  # PATH inside this function (mktemp/git then report 'command not found'). Use `rel`.
  local tmp wt staged parent rc=0 rel pending
  git -C "$ai_root" fetch origin main --quiet || { echo "拉取 origin/main 失败" >&2; return 1; }
  tmp="$(mktemp -d "${TMPDIR:-/tmp}/lag-deliver.XXXXXX")" || return 1
  wt="$tmp/wt"
  if ! git -C "$ai_root" worktree add --detach "$wt" origin/main >/dev/null 2>&1; then
    rm -rf "$tmp"
    echo "临时交付工作树创建失败" >&2
    return 1
  fi
  # Publish every inbox resource still pending locally plus the current target file, so an
  # earlier undelivered ready file is not stranded and dirty-index bypass still delivers this item.
  pending="$(
    {
      git -C "$ai_root" -c core.quotePath=false diff --name-only origin/main HEAD | grep '^notebooklm-resources/' || true
      printf '%s\n' "$relative_path"
    } | awk 'NF && !seen[$0]++'
  )"
  while IFS= read -r rel; do
    [[ -n "$rel" ]] || continue
    [[ -f "$ai_root/$rel" ]] || continue
    mkdir -p "$wt/$(dirname "$rel")"
    cp "$ai_root/$rel" "$wt/$rel"
    git -C "$wt" add -- "$rel"
  done <<< "$pending"
  staged="$(git -C "$wt" diff --cached --name-only)"
  if [[ -z "$staged" ]]; then
    git -C "$ai_root" worktree remove --force "$wt" >/dev/null 2>&1 || true
    rm -rf "$tmp"
    echo "目标资源与 origin/main 一致，无需重复提交" >&2
    return 0
  fi
  if printf '%s\n' "$staged" | grep -vq '^notebooklm-resources/'; then
    git -C "$ai_root" worktree remove --force "$wt" >/dev/null 2>&1 || true
    rm -rf "$tmp"
    echo "临时交付工作树暂存的文件不是 inbox 资源：$staged" >&2
    return 1
  fi
  if ! git -C "$wt" commit -q -m "feat: publish NotebookLM resource $resource_id"; then
    git -C "$ai_root" worktree remove --force "$wt" >/dev/null 2>&1 || true
    rm -rf "$tmp"
    echo "临时交付工作树提交失败" >&2
    return 1
  fi
  parent="$(git -C "$wt" rev-parse HEAD)"
  git -C "$wt" push origin HEAD:main || rc=$?
  git -C "$ai_root" worktree remove --force "$wt" >/dev/null 2>&1 || true
  rm -rf "$tmp"
  if [[ "$rc" != "0" ]]; then
    echo "临时工作树推送失败（commit $parent）" >&2
    return 1
  fi
  git -C "$ai_root" fetch origin main
  echo "已从临时工作树推送单一资源提交：$parent" >&2
  return 0
}

push_or_rebase() {
  local out pending foreign
  # Other sessions share this worktree and can leave their own unpushed commits in the range.
  # Publishing them would mix someone else's work into this delivery, and replaying them needs
  # a clean tree these sessions do not keep. When that is the case, publish only the pending
  # inbox files from a clean worktree and leave the shared branch alone.
  if git -C "$ai_root" fetch origin main --quiet 2>/dev/null; then
    pending="$(git -C "$ai_root" -c core.quotePath=false diff --name-only origin/main HEAD)"
    foreign="$(printf '%s\n' "$pending" | grep -v '^notebooklm-resources/' | grep -v '^$' || true)"
    if [[ -n "$foreign" ]]; then
      echo "待推送范围含其他会话的提交，改用临时工作树只交付 inbox 文件：$(printf '%s' "$foreign" | head -3 | tr '\n' ' ')" >&2
      deliver_in_clean_worktree
      return $?
    fi
  fi
  if out="$(git -C "$ai_root" push origin main 2>&1)"; then
    printf '%s\n' "$out"
    return 0
  fi
  printf '%s\n' "$out" >&2
  if ! printf '%s' "$out" | grep -Eq 'rejected|non-fast-forward|fetch first'; then
    echo "推送失败且不是远端前进导致，不自动重推" >&2
    return 1
  fi
  echo "远端已前进，fetch + rebase 后重推一次" >&2
  git -C "$ai_root" fetch origin main
  # Other sessions keep this worktree dirty with unrelated edits, and a rebase refuses to run
  # on a dirty tree (2026-11-28: the delivery of one item failed here, and the pending commit
  # could not be replayed). Autostash those edits for the duration of the replay, but only
  # when the incoming changes touch none of the dirty paths — otherwise the pop could
  # conflict and strand someone else's uncommitted work.
  local dirty incoming overlap
  dirty="$(git -C "$ai_root" -c core.quotePath=false status --porcelain --untracked-files=no | sed 's/^...//' | sort -u)"
  incoming="$(git -C "$ai_root" -c core.quotePath=false diff --name-only HEAD origin/main | sort -u)"
  overlap="$(comm -12 <(printf '%s\n' "$dirty") <(printf '%s\n' "$incoming"))"
  if [[ -n "${overlap//$'\n'/}" ]]; then
    echo "脏工作树与远端改动重叠，改用临时工作树只交付本文件" >&2
    deliver_in_clean_worktree
    return $?
  fi
  git -C "$ai_root" rebase --autostash origin/main
  # A previous item can leave one ready file behind as its own commit, so the range may hold
  # several pending resources. Every path in origin/main..HEAD must still be an inbox resource.
  local changed
  changed="$(git -C "$ai_root" diff --name-only origin/main HEAD)"
  if [[ -z "$changed" ]]; then
    echo "rebase 后没有待推送内容，停止" >&2
    return 1
  fi
  while IFS= read -r rel; do
    case "$rel" in
      notebooklm-resources/*.json) ;;
      *)
        echo "待推送内容包含非 inbox 文件（其他会话的未推提交），改用临时工作树只交付本文件：$rel" >&2
        deliver_in_clean_worktree
        return $?
        ;;
    esac
  done <<< "$changed"
  git -C "$ai_root" push origin main
}

if [[ "$dirty_index" == true ]]; then
  deliver_in_clean_worktree
else
  push_or_rebase
fi

remote_tracked_path="$(git -C "$ai_root" ls-tree -r --name-only origin/main -- "$relative_path")"
if [[ "$remote_tracked_path" != "$relative_path" ]]; then
  echo "远端 inbox 回读失败：origin/main 中没有 $relative_path" >&2
  exit 1
fi

local_blob="$(git -C "$ai_root" hash-object "$resource_real")"
remote_blob="$(git -C "$ai_root" rev-parse "origin/main:$relative_path")"
if [[ "$remote_blob" != "$local_blob" ]]; then
  echo "远端 JSON 与本地字节不一致：$relative_path" >&2
  exit 1
fi

echo "已推送且远端回读确认 NotebookLM 资源：$resource_id"
