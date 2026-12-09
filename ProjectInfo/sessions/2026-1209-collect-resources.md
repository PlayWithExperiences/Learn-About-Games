# 收集端：图文 18+2、视频 20（2026-12-09 · 记录：DSH）

本场为 07:40 定时自动化（无人值守、单会话直跑、未委派）。批次目录 `batch-20261209T0740-scheduled`，证据见该目录的 `batch-report.json`。

## 结果

- 预检 `ready_to_claim`，返回 20 个候选，开工前 `claimed_today=0`。
- claim 20/20：**ready 18、failed 2**。18 份 ready 全部推到 AI-Life-Mentor `origin/main`，本地 `git hash-object` 与远端 `ls-tree` blob 逐条一致。
- 18 份的思维导图都有查看器「全部展开」证据：层级 3、剩余折叠 0，内容节点 41–65。
- 视频阶段：**20 条 ready、0 失败**（64.1–82.1 s）。Learn API 回读全部 `status=ready` 且有 `stream_url`。
- 20 次 claim 用尽后 producer 预检为 `daily_limit_reached`（`remaining_today=0`），因此本日停止原因写的是「跑满 20 条」，不是候选耗尽。

## 两条失败

1. `youtube-kGvqlLlZUis`（Marvel's Spider-Man 实时布料）——30:11 领取，信息图卡片 2700 s 内始终没出现（9 次强制刷新后仍无该类型卡片），记 `generation` 失败。
2. `youtube-dKS2kaI3aXE`（对马岛之魂 战斗平衡与致死感）——`export` 阶段失败：`automation/browser/nblm-export-mindmap.cjs` 返回 1；demo 与信息图未进入上传/发布。

两条都在 ledger 留痕，未自动重试（需本人授权）。

## 运行中的一处环境故障

- 我开工前手工预启动的浏览器没带 `LAG_BROWSER_TTL_SECONDS`，`launch.cjs` 默认 TTL 3600 s，08:42 自动关闭。第 4 条正在等演示文稿卡片，读到 `STUDIO_LIST_FAIL: fetch failed`。
- 处理：立即按 headed + `LAG_CDP_PORT=9223` + `LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"` + TTL 43200 s 重开隔离画像；第 4 条在驱动强制刷新后恢复并完成。驱动自带的三次重开（09:36、12:28、14:17）全部成功。
- 没有改共享脚本（自动化规则禁止顺手改管线）。建议：`run-notebooklm-batch.sh` 的 `open_browser`/`restart_browser` 显式导出 `LAG_BROWSER_TTL_SECONDS`（如 43200），否则外部预启动的浏览器仍会在 60 分钟后自关，恰好落在「每 6 条重开」的窗口里。

## 视频用量（开工前从界面读取）

- 设置 → 用量：当前周期已用 **17%**（界面写重置 4:38 PM），每周已用 **11%**（重置 Dec 11 7:38 AM）。
- 本场没有遇到配额阻断，20 条都生成成功；用量证据在 `video-usage.json`。

## 收尾

- 清理：`prune-delivered-notebooklm.py --apply` 删除 0 项、无 issues（回执 `retention-20261209T191118832832.json`）。
- 浏览器已关，无残留 item/driver 进程。
- LAG 主分支推送 `7075edb`（只含本轮会话记录与本段进度），部署工作流 run 48289238323 **success**；线上首页与 `/resources/` 均 HTTP 200。
- 待本人定：2 条 failed 是否重试；浏览器 TTL 是否写进批量脚本。
