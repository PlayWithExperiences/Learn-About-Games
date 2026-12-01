# 2026-12-01 07:40 收集批：图文 15 / 5，视频 15

决策：無涘（既有 07:40 例行任务；11-25「视频与图文同量、每天 20 条」决定）｜执行与记录：DSH

## 结果

- **图文**：claim 20/20（当日额度用满，`remaining_today=0`）。`ready` 15，远端 `origin/main` 逐个按 `git hash-object` 与 blob 核对一致；failed 5。
- **视频**：15 条 `ready`（今日 15 条新资源全部出片），`/api/learn?refresh=1` 回读全部 `status=ready` 且有 `stream_url`。20 次循环里另 5 次是同一历史候选 `youtube-61YNkTv3xgM` 的重试（工作本没有它的来源，注册器拒绝记失败）。
- 浏览器：按调度要求 **headed** 启动（headless 会被 `location=unsupported` 拦截），CDP 9223，复用隔离画像保留登录态；每 6 条重开一次，08:50、10:46、11:59 三次全部恢复，面板全程可用。

## 五条失败（阶段与可核查现象）

1. `youtube-BbZ-3rc2vQ0`（微型复盘）— `upload`：信息图已上传并回读 200，思维导图上传时 PicGo 返回 HTTP 500（`ITEM_FAIL stage=upload: HTTP Error 500`）。
2. `youtube-810Ft8NI7y4`（协作谈判）— `upload`：PicGo 记录信息图上传成功（08:50:42），随后远端回读报 `urlopen error EOF occurred in violation of protocol`，按合同判失败。
3. `youtube---3meejDM-U`（侦探游戏叙事推理）— `generation`：演示文稿卡 2700 秒未出现（11 次强制刷新后仍是 177 张卡），信息图与导图已就绪。
4. `youtube-mGHCOOnI5aE`（孤岛惊魂 6 天气系统）— `export`：`nblm-export-image-artifact.cjs` 超时 900 秒，三卡已生成但信息图导出未完成。
5. `youtube-MQw8hwHIi7k`（使命驱动型游戏）— `isolate-source`：导入来源标题仍是 YouTube URL 占位符，`nblm-isolate-source.cjs` 返回 1，未能证明只保留本条来源。

五条均按 producer `fail` 留下阶段与原因，未删除 ledger 记录，未伪造 ready。失败条目目录中的导出文件仍保留在本机。

## 视频阶段

- 12:24 启动 `node automation/run-learning-video-batch.mjs --max 20`，15:31 结束；15 条 ready，零真实失败，暂存目录已清空。
- 15 条覆盖今日全部新资源；历史候选 `youtube-61YNkTv3xgM`（2026-11-27 的「Creating Resonance with Thematic Tabletop Game Design」）仍缺工作本来源，驱动再试 4 次后到循环上限。该候选已在 11-30 报告过，属同一未解问题。

## 开工环境核对（无修复动作）

- PicGo 存活（`GET /upload` 返回 404 即视为进程在线）；AI-Life-Mentor 索引干净、`git fetch origin main` 成功，交付走脚本的临时工作树路径。
- 显式 `export LAG_CDP_PORT=9223` 并带 `LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"`，避免 11-30 的端口回落与 viewer 本地网络拦截。
- 预检 20 条候选，与昨日批次无重复；昨日 3 条 failed 未被重试（需本人授权）。

## 待本人决定

- 5 条失败图文是否重试（技能规定 failed 重跑须显式授权，且会再计当日 claim）。
- 历史视频候选 `youtube-61YNkTv3xgM` 是否把来源重新导入当前工作本，或改用旧本单独出片。
- LAG 公开主分支的推送仍需具体授权；本轮改动只在本地提交。

## 边界与证据

- 本轮报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261201T0740-scheduled/batch-report.json`；`batch.log`、`video.log`、`preflight.json`、`items.json` 同目录。
- 清理：`prune-delivered-notebooklm.py --apply` 0 项，回执 `retention-20261201T153201821536.json`（交付经临时工作树，无本地交付克隆可清）。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容；未上传视频到公开托管。
- 原始对话：`/Users/haodong/.dsh/sessions/--Users-haodong-Documents-AI-DeepSeek-Misc--/session-69954677-635f-488a-8ef3-47358f8623b2/session.v4.jsonl.zstd`（写本文件时仍在追加；本场未另写 dialogues 副本）。

## 下一步

- 下一次 07:40 批次：同样先 `export LAG_CDP_PORT=9223`、带 `LAG_CHROME_ARGS`，headed 启动；预检若返回 `daily_limit_reached` 或浏览器不可用，按技能如实记录，不伪造候选失败。
- 工作本当前 177 卡 / 61 来源；若再出现导出超时或演示文稿长时间无卡，按 11-27 的先例评估是否轮换。
