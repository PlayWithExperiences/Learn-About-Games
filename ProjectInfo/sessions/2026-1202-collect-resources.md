# 2026-12-02 07:40 收集批：图文 17 / 3，视频 17

决策：無涘（既有 07:40 例行任务；11-25「视频与图文同量、每天 20 条」决定）｜执行与记录：DSH

## 结果

- **图文**：claim 20/20（当日额度用满，`remaining_today=0`）。`ready` 17，远端 `origin/main` 逐个按 `git hash-object` 与 blob 核对一致（17/17）；failed 3。
- **视频**：17 条 `ready`（今日 17 条新资源全部出片），`/api/learn?refresh=1` 回读全部 `status=ready` 且有 `stream_url`（17/17）。20 次循环里另 3 次是同一历史候选 `youtube-61YNkTv3xgM` 的循环，未出片。
- 浏览器：按调度要求 **headed** 启动（headless 会被 `location=unsupported` 拦截），CDP 9223，复用隔离画像保留登录态；每 6 条重开一次（08:47、09:58、11:01），三次均在 7 秒内恢复，其余时间面板全程可用。

## 三条失败（阶段与可核查现象）

1. `youtube-2xPQNF5NMH4`（中国乐器配乐）— `upload`：图床上传后远端回读报 `urlopen error EOF occurred in violation of protocol (_ssl.c:1129)`，按合同判失败。PicGo 进程全程在线（`GET /upload` 404）。
2. `youtube-DcxRUc092WY`（小体量游戏变大）— `isolate-source`：来源面板未收敛到本条唯一来源，`nblm-isolate-source.cjs` 退出 1，未发起生成。
3. `youtube-HrUF-LFTs-A`（Clash of Clans 到 Everdale）— `summary`：抽取到 11 条问答，低于合同要求的 12 条（`EXTRACT_FAIL: expected at least 12 answer(s), saw 11`）。

三条均按 producer `fail` 留下阶段与原因，未删除 ledger 记录，未伪造 ready。失败条目目录中的证书与导出文件保留在本机。

## 视频阶段

- 11:21:47 启动 `node automation/run-learning-video-batch.mjs --max 20`，15:03:32 结束；17 条 ready，三条失败尝试均属历史候选 `youtube-61YNkTv3xgM`。
- `youtube-61YNkTv3xgM`（「Creating Resonance with Thematic Tabletop Game Design」，2026-11-27 遗留）的工作本里没有其来源（当前 81 条来源）；隔离阶段判定缺来源，注册器又拒绝为不存在的记录写失败（`不能把未知任务或已经可用的视频覆盖为失败`），驱动循环 3 次后到 `--max 20` 上限。该候选在 11-30、12-01 报告过，属同一未解问题。
- 暂存目录已清空（17 条登记成功后删除下载副本，`video-downloads/` 为空）。

## 开工环境核对（无修复动作）

- PicGo 存活；AI-Life-Mentor 存在未暂存改动，交付脚本改走临时工作树，逐个资源提交并 push，远端 blob 回读 17/17 一致。
- 显式 `export LAG_CDP_PORT=9223` 并带 `LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"`，避免端口回落与 viewer 本地网络拦截。
- 预检 20 条候选，与昨日批次无重复；昨日 3 条 failed 未被重试（需本人授权）。

## 待本人决定

- 3 条失败图文是否重试（技能规定 failed 重跑须显式授权，且会再计当日 claim）。
- 历史视频候选 `youtube-61YNkTv3xgM` 是否把来源重新导入当前工作本，或改用旧本单独出片。
- LAG 公开主分支的推送仍需具体授权；本轮改动只在本地提交。

## 边界与证据

- 本轮报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261202T0740-scheduled/batch-report.json`；`batch.log`、`video.log`、`preflight.json` 同目录。
- 清理：`prune-delivered-notebooklm.py --apply` 0 项，回执 `retention-20261202T150502711934.json`（交付经临时工作树，无本地交付克隆可清）。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容；未上传视频到公开托管。
- 原始对话：`/Users/haodong/.dsh/sessions/--Users-haodong-Documents-AI-DeepSeek-Misc--/session-5afc79a3-6630-4c33-b3be-6943009772a3/session.v4.jsonl.zstd`（写本文件时仍在追加；本场未另写 dialogues 副本）。

## 下一步

- 下一次 07:40 批次：同样先 `export LAG_CDP_PORT=9223`、带 `LAG_CHROME_ARGS`，headed 启动；预检若返回 `daily_limit_reached` 或浏览器不可用，按技能如实记录，不伪造候选失败。
- 工作本当前 225+ 卡 / 81 来源；若再出现导出超时或演示文稿长时间无卡，按 11-27 的先例评估是否轮换。
