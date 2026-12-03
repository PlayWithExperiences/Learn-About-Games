# 2026-12-03 07:40 收集批：图文 19 / 1，视频 19

决策：無涘（既有 07:40 例行任务；11-25「视频与图文同量、每天 20 条」决定）｜执行与记录：DSH

## 结果

- **图文**：claim 20/20（当日额度用满，`remaining_today=0`）。`ready` 19，AI-Life-Mentor `origin/main` 逐个按 `git hash-object` 与远端 blob 核对一致（19/19）；failed 1。
- **视频**：19 条 `ready`（本轮 19 条新资源全部出片），`/api/learn?refresh=1` 回读全部 `status=ready` 且有 `stream_url`（19/19）；合计 149,038,621 B，时长 53.6–77.9 秒。
- 浏览器：按调度要求 **headed** 启动（headless 会被 `location=unsupported` 拦截），CDP 9223，复用隔离画像保留登录态；每 6 条重开一次（08:50、10:06、11:22），三次均在 7 秒内恢复，其余时间面板全程可用。

## 一条失败（阶段与可核查现象）

1. `youtube-LqC0TfPmgbA`（时间循环如何影响《Deathloop》叙事设计）— `upload`：四项资产都已生成（导图查看器「全部展开」实测深度 3、0 折叠），上传图床后远端回读报 `urlopen error EOF occurred in violation of protocol (_ssl.c:1129)`，按合同判失败。PicGo 进程全程在线（`GET /upload` 404）。生成物留在该条目目录，未重试。

## 视频阶段

- 11:48:10 启动 `node automation/run-learning-video-batch.mjs --max 20`，15:30:11 结束；19 条 ready。
- 20 次循环里另 1 次是历史候选 `youtube-61YNkTv3xgM`（2026-11-27 遗留「Creating Resonance with Thematic Tabletop Game Design」）：工作本（当前 101 条来源）没有其来源，隔离阶段判缺来源，注册器拒绝为不存在的记录写失败；候选耗尽后结束。该候选在 11-30、12-01、12-02 报告过，属同一未解问题。
- 暂存目录已清空（19 条登记成功后删除下载副本，`video-downloads/` 为空）。

## 开工环境核对（无修复动作）

- PicGo 存活；AI-Life-Mentor 存在未暂存改动，交付脚本改走临时工作树，逐个资源提交并 push，远端 blob 回读 19/19 一致。
- 显式 `export LAG_CDP_PORT=9223` 并带 `LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"`，避免端口回落与 viewer 本地网络拦截。
- 预检 20 条候选，与昨日批次无重复；历史 failed 未被重试（需本人授权）。

## 待本人决定

- 本轮 1 条失败图文是否重试；该条四项资产已生成，可用 `finish-notebooklm-item.py` 只补「导出 → 上传 → 发布」，不重新调用 NotebookLM。若不重试，本机保留条目目录与失败记录。
- 历史视频候选 `youtube-61YNkTv3xgM` 是否把来源重新导入当前工作本，或改用旧本单独出片。
- LAG 公开主分支的推送仍需具体授权；本轮改动只在本地提交。

## 边界与证据

- 本轮报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261203T074014-scheduled/batch-report.json`；`batch.log`、`video.log`、`preflight.json`、`driver.log` 同目录。
- 清理：`prune-delivered-notebooklm.py --apply` 回执见本轮报告 `prune` 字段。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容；未上传视频到公开托管。
- 原始对话：`/Users/haodong/.dsh/sessions/--Users-haodong-Documents-AI-DeepSeek-Misc--/session-eecbb1bc-fc04-40af-a82e-bb5ea06bacb3/session.v4.jsonl.zstd`（写本文件时仍在追加；本场未另写 dialogues 副本）。

## 下一步

- 下一次 07:40 批次：同样先 `export LAG_CDP_PORT=9223`、带 `LAG_CHROME_ARGS`，headed 启动；预检若返回 `daily_limit_reached` 或浏览器不可用，按技能如实记录，不伪造候选失败。
- 工作本当前 375 卡（本轮新增 19 组四资产）/ 101 来源；若再出现导出超时或演示文稿长时间无卡，按 11-27 的先例评估是否轮换。
