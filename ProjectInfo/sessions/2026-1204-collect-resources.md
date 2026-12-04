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
