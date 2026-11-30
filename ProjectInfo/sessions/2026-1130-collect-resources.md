# 2026-11-30 07:40 收集批：图文 17 / 3，视频 17

决策：無涘（既有 07:40 例行任务；11-25「视频与图文同量、每天 20 条」决定）｜执行与记录：DSH

## 结果

- **图文**：claim 20/20（当日额度用满，`remaining_today=0`）。`ready` 17，远端 `origin/main` 逐个按 `git hash-object` 与 blob 核对一致；failed 3。
- **视频**：17 条 `ready`，`/api/learn?refresh=1` 回读全部 `status=ready` 且有 `stream_url`。同一候选 `youtube-61YNkTv3xgM` 被挑中 3 次（轮换后的工作本没有它的同名来源，注册器拒绝 `fail` 记录），第 20 次循环后停止；配额未阻断。
- 新工作笔记本 `a136176d` 第二个完整日：20 条连跑无面板失效，浏览器每 6 条重开一次（3 次重开均恢复）。

## 三条失败（阶段与可核查现象）

1. `youtube-5NEqqz5eq_w`（博物馆互动叙事）— `export`：导图查看器「全部展开」后只有 2 级节点（要求 ≥3），`MINDMAP_FAIL: depth 2 below root, need >= 3`。信息图与演示文稿卡已就绪，按合同不发布。
2. `youtube-6bOfLEVy5Qo`（银河护卫队面部动画）— `generation`：信息图卡片自身报「信息图生成失败。请试试新的生成请求。」。
3. `youtube-MYZ-Agw4d1A`（技术设计师身份）— `generation`：演示文稿卡 2700 秒未出现有效卡（11 次强制刷新后仍 115 张）；Studio 里能看到一条「未能生成演示文稿」错误行，信息图与导图已就绪。

## 开工前修的三处环境问题

1. **`node_modules` 整个缺失**：`automation/browser/launch.cjs` 无法 `require('@playwright/test')`，浏览器起不来。用 `npm ci` 按 `package-lock.json` 装回 301 个包（`@playwright/test` 1.62.1），未改 `package.json`/lock。
2. **CDP 端口不一致**：`run-notebooklm-batch.sh` 把 Chrome 起到 9223，但 `run-notebooklm-item.py` 在环境里没有 `LAG_CDP_PORT` 时回落 9222，首条直接 `STUDIO_LIST_FAIL: fetch failed`（未消耗 claim）。以 `LAG_CDP_PORT=9223` 启动驱动后正常。**下次无人值守跑批必须显式导出这个变量**，否则会重复这次的首条失败。
3. **交付被他人暂存改动挡住**：AI-Life-Mentor 共享工作树暂存着另一会话的 `ProjectInfo/sessions/2026-1127-director-continuation.md`，`publish-notebooklm-resource.sh` 为防混入而拒绝提交，前两条 ready 卡在 `deliver`。处理：先把暂存差异快照到本轮报告目录，`git restore --staged` 该文件（内容不动），两条经脚本重新交付成功，其后 15 条一次交付成功。16:23 另一会话的「留痕自动提交」（`cec9f76`）已把该文件连同改动提交，索引现已干净、内容未丢。

## 待本人决定

- 3 条失败图文是否重试（技能规定 failed 重跑须显式授权，且要新的一天 claim）。
- 视频候选 `youtube-61YNkTv3xgM` 需要把来源重新导入当前工作本，或改用旧本专门做视频。
- LAG 公开主分支的推送与发布仍需具体授权；本轮改动只在本地提交。

## 边界与证据

- 本轮报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261130T0740-scheduled/batch-report.json`；`batch.log`、`video.log`、`preflight.json` 同目录。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容；未上传视频到公开托管。
- 原始对话：`/Users/haodong/.dsh/sessions/--Users-haodong-Documents-AI-DeepSeek-Misc--/session-fc99450f-9f8a-4174-8e8f-bf5e216195a7/session.v4.jsonl.zstd`（写本文件时仍在追加）。

## 下一步

- 下一次 07:40 批次：先 `export LAG_CDP_PORT=9223` 再跑 `automation/run-notebooklm-batch.sh 20`；或把端口透传写进驱动，避免靠人工变量。
- 预检若返回 `daily_limit_reached` 或浏览器不可用，按技能如实记录，不伪造候选失败。
