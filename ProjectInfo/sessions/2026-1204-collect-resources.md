# 2026-12-04 07:40 收集批：图文 5 / 15，视频 3

决策：無涘（既有 07:40 例行任务；11-25「视频与图文同量、每天 20 条」决定）｜执行与记录：DSH

## 结果

- **图文**：claim 20/20（`remaining_today=0`，收尾预检返回 `daily_limit_reached`）。`ready` 5，AI-Life-Mentor `origin/main` 五条逐个推送并在交付脚本内回读 blob；failed 15。
- **视频**：本轮 5 条新资源里 3 条出片（`/api/learn?refresh=1` 回读 `status=ready` 且有 stream）：`wn27AGuE49A` 7,992,889 B / 59.5 s、`fShx5qVhF3k` 6,891,205 B / 70.0 s、`fOS4q3WeJr4` 6,389,392 B / 59.9 s。另 2 条失败（见下）。
- 浏览器：headed、CDP 9223、复用隔离画像；每 6 条重开（09:28、09:40、10:03），三次都恢复。

## 主要故障：工作本重复来源卡让隔离卡死（09:29 起）

- 从第 7 条 `911ZXqX3cSU` 起，`isolate-source` 连续失败 12 条，另有 1 条演示文稿导图导出超时（`hz0g9MqSkwo`）、1 条由执行者中断（`zNZcJMHv2hk`，第 20 次 claim 后主动停批次）。
- 根因：工作本来源面板里 `Designing Great UX into Your Game Board and Pieces` 有**两张同名卡**；`automation/browser/nblm-isolate-source.cjs` 用 `aria-label` 找复选框，`find` 每次命中同一张，点一下取消、下一轮又点回去，`PASSES_USED` 用尽时仍有 N 条选中。每条失败的来源留在选中态，叠加到下一条，最多 11 条。
- 处置：用一次性 CDP 脚本按**索引**逐条取消选中，11 条全部清掉（只改界面状态，未删内容）。之后视频阶段 `[isolate] {"ok":true}`，恢复正常。
- 未做：重复来源卡保留；隔离脚本未改（同名来源仍会触发同一循环）。诊断见本轮 `incident-isolate-dup-source.md`。

## 视频阶段

- 10:16 启动，11:27 结束；`--max 20`。第一次启动在第 1 条 `AdCgi9E90jw` 上 isolate 抛错后整进程退出，未写失败记录（`ringVideo(['fail'])` 子命令非零退出会让 catch 里的第二次调用再抛），失败由执行者补记。清空选中状态后重启，后 3 条正常。
- `UGFDxbO16is` 对话框接受了「立即生成」，但 25 分钟内没有出现该来源的成片卡，按合同判 `card_timeout`。
- 16 次循环空转在历史候选 `61YNkTv3xgM`：其来源不在工作本，注册器又没有该 id 的记录，`fail` 被拒，`next` 反复返回同一条。这是 11-30 起就报告过的同一未解问题，本轮吃掉了剩余循环预算。

## 待本人决定

- 15 条失败图文是否授权重试（技能要求显式授权；重跑保留旧失败记录并重新计入当天 claim）。
- 工作本里那条重复来源是否授权删掉一份。
- 是否授权修 `nblm-isolate-source.cjs`（同名来源时按索引/未选中实例去重，或隔离前先清空选中）。
- `UGFDxbO16is`、`AdCgi9E90jw` 两条视频是否重做（成片卡超时、隔离失败）；`61YNkTv3xgM` 是否把来源导回工作本。
- LAG 公开主分支推送仍需具体授权；本轮改动只在本地提交。

## 边界与证据

- 本轮报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261204T074039-scheduled/batch-report.json`；`batch.log`、`video.log`、`preflight.json`、`preflight-after.json`、`driver.log`、`readiness.json` 同目录。
- 清理：`prune-delivered-notebooklm.py --apply` 无文件可清（交付走临时工作树），回执 `retention-20261204T113202246548.json`。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容；未上传视频到公开托管。
- 原始对话：`/Users/haodong/.dsh/sessions/--Users-haodong-Documents-AI-DeepSeek-Misc--/session-50d3385c-5899-444e-a889-43cbe9a43204/session.v4.jsonl.zstd`（写本文件时仍在追加；本场未另写 dialogues 副本）。
- LAG 仓库本轮只做本地提交（`f74183e`），未推送公开主分支。

## 下一步

- 下一次 07:40 批次前，先确认工作本没有遗留选中项（本轮已清空）；若再出现同名来源卡，隔离仍会卡死。
- 浏览器启动、端口与 `LAG_CHROME_ARGS` 按 12-03 的同样参数；预检若返回 `daily_limit_reached` 或浏览器不可用，如实记录。

## 系统性修复（2026-12-04 20:00 后，本人要求「系统性修复」）

改了三处，对应今天暴露的四条故障链。均不改变 v2 资源合同与去重语义。

1. **`automation/browser/nblm-isolate-source.cjs`（`2757ace`）**
   - 复选框改成**按位置寻址 + 点击前核对 label**。同名两张来源卡的 `aria-label` 相同，旧的按名查找每次都命中同一张，点一下取消、再点回去。
   - 每条失败路径退出前做一次**清理**（把仍选中的来源全部取消），避免把脏选中态留给下一条。
   - 失败信息不再倾倒全部 116 个来源名（report.json 会被截断），改为报总数与近似命中。
   - 新增 `--dry-run`：只打印「当前选中 + 计划取消几条」，不动界面，供下次排查用。
   - 实测（真实工作本，不耗 claim）：故意选中 4 条（含那条重复来源的两张）→ 隔离目标 4 次点击收敛，`ISOLATED`；目标不存在时 `CLEANUP: cleared 1 | still checked 0`。

2. **`automation/run-learning-video-batch.mjs`（`2757ace`）**
   - 新增 `recordFailure()`：`learning-video.mjs fail` 被拒时子进程退出码为 1，`execFileSync` 会抛；旧代码在 catch 里再调用一次，直接把整个驱动打死，记录停在 `generating`（今天的 `AdCgi9E90jw`）。现在只记 `fail-record-refused` 并继续。
   - 同一候选连续返回 3 次即停（`candidate_not_advancing`）。`61YNkTv3xgM` 今天空转 16 次，就是这条缺失。
   - 冒烟：`--max 0` 正常收尾。

3. **`automation/run-notebooklm-batch.sh`（`2757ace`）**
   - 同一阶段连续失败 3 次即 `BATCH_STOP repeated_stage_failure`，不再把当天 claim 烧在同一处；阈值可用 `LAG_STOP_AFTER_REPEATED_FAILS` 覆盖。
   - 用今天的真实 batch.log 回放：会在第 9 条（第 3 次 `isolate-source` 失败）停下，**少烧 11 个 claim**，剩下 5 条可继续。

4. **`automation/browser/nblm-set-sources.cjs`（`c2df417`，按本人「安全合并提交」指示）**
   - 同样的按名查找缺陷：生成对话框的来源选择器也用它，重复卡会让取消选中来回切换、并把「基于 N 个来源」的风险留给成片。
   - 改成按位置 + 核对 label、末位优先、连续 3 次无进展即停并清理，另加 `--dry-run`；「找不到 keep」这条失败路径也补了清理。
   - 与工作区里 2026-11-28 的未提交守卫（视频对话框开着时拒绝执行，理由是该对话框有自己的选择器）一并提交：两处改动在同一 hunk，逐行拆分只会制造假历史，提交信息里写明来源。
   - 实测：dry-run 读到 117 个复选框（116 来源 + 选择所有来源）；失败路径 `CLEANUP: checked now 0`。成功路径需要打开生成对话框，未做端到端验证以免触发配额消耗。

5. **`automation/browser/cdp.cjs`（`1364cd2`，同为「安全合并提交」）**
   - 工作区里从 2026-09-10 起压着一份未提交的手工调试扩展：`clickxy`/`typexy`/`dlto` 子命令 + 用法头修正（`cdp.js`→`cdp.cjs`）。`state`/`shot`/`goto`/`eval` 行为未变。
   - 顺手修掉一处死代码：usage 里写了 `typexy`，外层的命令分发却没包含它，调用会静默无反应。
   - 验证：`node --check`；`state` 仍能打印目标并截图。

### 仍然保留、需要本人定

- 工作本里那条重复来源卡还在（现在隔离能容忍它，不会再卡死；但它是重复内容）。
- 15 条失败资源未重试；2 条视频未重做。
- LAG 主分支未推送。
