# 2026-12-24 收集端：连续导图导出超时后主动停批（9 次 claim，0 ready / 9 failed），视频阶段无候选

决策：無涘（既有长期授权）｜记录：DSH（scheduled collect-resources-about-game）

| 项目 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单启用），候选 2454，当日 claim 0，剩余 20 |
| 图文 | 9/20 claim；ledger **ready 0、failed 9**（8 条 export 为同一导图 CDP 超时，1 条 summary 问答数不足）；剩余 11 次 claim 主动保留 |
| 来源 | 9/9 `import-source.reused=false`，来源 420→429；无 ready 可交付或核验 |
| 视频 | `no_candidate`（0 ready / 0 failed）：计划仅 1 条材料（Venba）且已有 ready 视频记录；未领取、未生成、未耗视频额度 |
| 清理 | `prune-delivered-notebooklm.py --apply` 成功：0 份移除，0 bytes，`issues=[]`；回执 `retention-20261224T095856656590.json` |

未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。没有新资料进入 AI-Life-Mentor 收件箱，**本轮没有可确认可用的新内容**。

## 停止原因（本轮重要决定）

- 09:54 在领取第 10 个候选 `youtube-mbOPAHwQmhk` 前停止基础资源批次。当时该候选仍停在 claim 前（`pre-claim-source-lookup`），未消耗 claim；ledger 中今日只有 9 条记录，9 条均为 `failed`。
- 停止前最后 **连续 3 个**已 claim 候选 `youtube-9O9Q8OVWrFA`、`youtube-r-gxa2Z3rOs`、`youtube-ILFzKNLAwVQ` 都在 `export` 阶段以相同症状 `MINDMAP_FAIL: cdp timeout Runtime.evaluate` 失败；全天 8/9 条命中同一导出故障。
- 脚本自带的同阶段连败保护是 `STOP_AFTER_REPEATED_FAILS=3`，但它按 driver 调用计数；本轮每次 driver 都先因下一个候选的 claim 前 `studio-read` 阻断（rc=3，不耗 claim）退出，下一次重开浏览器后连败计数被重置。因此脚本层面始终只记录 `FAIL_STREAK ... count=1`，没有自动触发总停批，而实际连续失败已越过 3 次门槛。
- 本会话没有绕过该保护继续重启领取，而是按同阶段连败保护的本意主动停批，避免余下 11 次 claim 继续消耗在同一个卡住的导出步骤，并避免给已过大的工作本再增加卡片。这是操作者对既有保护意图的判断；共享脚本、ledger 与配置均未改动。
- 停止后复核 `preflight-after-batch.json`：`status=ready_to_claim`，`claimed_today=9`，`remaining_today=11`，候选 2454。

## 预检与就绪

- 07:40 运行只读预检并保存原始 `preflight.json`：`ready_to_claim`，`order=library`，候选 2454，当日已 claim 0。
- 第一次 claim 前复用隔离画像的 headed Chrome（CDP 9223，`LAG_BROWSER_TTL_SECONDS=43200`，`LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"`）。只读探针通过：页面 `ready_state=complete`、徽标 ULTRA、无登录提示；Studio 面板 true、10 个新建控件、1393 张卡、187 张视频卡、来源 420 条；deck 与 chat 可用。证据见 `browser-readiness.json`、`probe-*.json`、`page-evidence.json`。未消耗 claim。
- 该批启动时读取到 `storage_mode=option1`（WebP 分卷 GitHub 图片 + Google Drive PPTX）；但 8 条导出失败均发生在导图导出阶段，另 1 条在 summary 失败，**本轮没有执行任何上传或 ready 发布**。

## 驱动过程与失败明细

8 段 driver 调用（`BATCH_START..BATCH_END`）共发出 9 次 claim；每次 claim 后下一个候选都在 claim 前遇到 Studio 列表/CDP 读取超时（rc=3，不耗 claim），supervisor 重启同一隔离画像后继续，7 个被挡候选后来补齐领取，第 8 个 `youtube-mbOPAHwQmhk` 在停批时尚未领取。全日志共 17 条 `ITEM_FAIL` = 9 条已 claim 候选失败 + 8 条 claim 前阻断（其中前 7 条后来被领取，最后 1 条对应未领取的停止候选）。

| resource_id | 标题 | 失败阶段 | 实际原因 |
| --- | --- | --- | --- |
| `youtube-j2atS6K3ItE` | Rovio: A Two Year Journey into Modernizing the Production Process | export | 导图导出 `MINDMAP_FAIL: cdp timeout Runtime.evaluate` |
| `youtube-HVpcRXVkQl0` | Crash Course in Online Features for Programmers | export | 同上 |
| `youtube-VM1pV_6IE34` | This is a Talk About Tutorials, Press A to Skip | export | 同上 |
| `youtube-Rz7WwwlDjOA` | Next Level Creature Sound Design | export | 同上 |
| `youtube-Q8BX0nXfPjY` | Machine Learning for Optimal Matchmaking | export | 同上 |
| `youtube-6CrX9B3HQAw` | GDC Plays The Outer Worlds with Tim Cain and Leonard Boyarsky | summary | `nblm-extract-answer.cjs` 要求至少 12 条，实际 11 条（`ANSWERS: 11 | required: 12`） |
| `youtube-9O9Q8OVWrFA` | Game a Week: Teaching Students to Prototype | export | 导图导出 `MINDMAP_FAIL: cdp timeout Runtime.evaluate` |
| `youtube-r-gxa2Z3rOs` | AMA: Diverse Teams | export | 同上 |
| `youtube-ILFzKNLAwVQ` | Narrative Nuances on Free-to-Play Mobile Games | export | 同上 |

- 8 条导图超时条目均已生成并在 Studio 看到三项卡片（信息图、思维导图、演示文稿），随后在 `nblm-export-mindmap.cjs` 的 CDP `Runtime.evaluate` 处超时；按技能不能把已生成卡片或预览当作导出成功，故全部记为 `failed`，没有 ready、上传或交付。
- 9 条均由 producer `fail` 原子记录，保留 `generation_run_id` 与原因；未自动重试、未重置、未改 ledger。失败明细与 `generation_run_id` 见 `batch-report.json` 的 `resource_stage.failure_breakdown`。
- 来源核对：9 条 `import-source.reused=false`，导入标题与目录标题一致或由本视频 URL 占位后解析为正确标题；`import-source` 无复用、来源 420→429（+9）与 9 次新导入一致。因没有 ready，独立来源核对行数为 0。
- 工作本规模（停批后只读探针）：1417 张 Studio 卡、187 张视频卡、429 条来源；较开工前 +24 卡（8 个生成条目 × 3 张）和 +9 来源。收工时已关闭浏览器，无残留采集进程。

## 独立核对与收件箱

- `verify-ready-remote.py` 使用带 Pillow / python-pptx 的运行时，独立取 `AI-Life-Mentor` 的 `origin/main` 并生成 `ready-verification.json`：本轮 `ready_audited=0`，`problems=[]`，`all_ok=false`（没有可核对对象，不能当作验证通过）。
- AI-Life-Mentor 收件箱没有本轮新增或修改的 ready JSON；未检查或消费任何 ready 队列内容。`exact delivery` 只适用于 ready 结果，本轮无适用对象。
- 无信息图、思维导图、PPTX 产物交付；未验证或声称任何公开网站可见。`Option 1` 本轮未被真实上传触发，其端到端首轮验证仍需后续有成功导出时确认。

## 视频阶段（可选私人学习）

- 基本批次结束后读取 `learning/plan.json` 的 `media_policy.video.enabled=true`；计划只有 1 条材料 `source:https://www.youtube.com/watch?v=2RPdqg5fiz8`（Venba），已有 `ready` 视频记录 `venba-video-20261110.json`。
- 重开同一隔离画像的 headed Chrome，只读探针通过：页面 `ready_state=complete`、ULTRA、无登录提示；Studio 面板 true、10 个新建控件、1417 张卡、187 张视频卡、429 条来源；1 个可见且可用的「视频概览」控件；deck 与 chat 可用。证据见 `video-readiness.json`、`video-studio-probe.json`、`video-deck-probe.json`、`video-chat-probe.json`、`video-page-evidence.json`、`video-readiness-evidence.json`。
- 注册器 `learning-video.mjs next` 返回 `{"ok":true,"status":"no_candidate","candidate":null}`；`node automation/run-learning-video-batch.mjs --max 20` 退出 0，日志 `[no-candidate]`、`[done] {"ready":0,"failed":0,"stop_reason":"no_candidate"}`。按技能不改按最近入库补选；未领取、未生成、未耗视频额度；未出现需要读取配额阻断的场景。

## 清理

- 按技能先写完本轮 `batch-report.json`，再执行 `python3 automation/prune-delivered-notebooklm.py --batch-dir <本轮 runs 目录> --apply`，rc=0。
- 结果为 **0 份移除 / 0 bytes / `issues=[]`**（回执 `~/.local/state/learn-about-games/notebooklm-daily/retention-20261224T095856656590.json`）。本轮无 ready 或已交付资源，失败条目的本地失败证据、`artifacts/`、日志、报告和 ledger 均保留；未误删任何未交付媒体。
- 清理后报告已重新生成并纳入回执；独立核对在清理前后均为 0 条 ready，未发生“清理后无对象”以外的变化。

## 待本人决定

1. **工作本规模与导图导出阻塞**：工作本现 1417 张 Studio 卡 / 429 条来源，连续 8 条在 `nblm-export-mindmap.cjs` 的 CDP `Runtime.evaluate` 超时；本轮按同阶段连败保护主动停批，保留 11 次当日 claim。是否轮换或拆分工作本（或允许清理旧来源/卡片）需本人决定。
2. **9 条 failed 是否授权重跑**：本轮未重试；若授权，需逐条使用 producer `retry` 并提供准确的上一轮 `generation_run_id`，保留原失败记录且重新计入当天 claim。
3. **共享管线是否修**：是否授权排查/调整导图导出超时、claim 前 Studio 读取超时，以及让同阶段连败保护跨 driver 调用保持计数（本轮未改任何共享脚本/配置）；同时上轮遗留的工作本轮换与来源复用校验（`youtube-WS82R3o2dts` 等）仍待定。

## 证据

- 批次报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261224T0740-scheduled/batch-report.json`
- 同目录：`preflight.json`、`preflight-after-batch.json`、`browser-readiness.json`、`stop-reason.json`、`probe-*.json`、`page-evidence.json`、`batch-supervisor.log`、`launch-supervisor.log`
- 视频：`video-readiness.json`、`video-readiness-evidence.json`、`video-studio-probe.json`、`video-deck-probe.json`、`video-chat-probe.json`、`video-page-evidence.json`、`video-next.json`、`video.log`、`video.err`、`video-rc.json`
- 独立核对：`ready-verification.json`、`verify-ready-remote.out`、`verify-ready-remote.err`
- 清理：`prune.out`、`prune.err`、`retention-20261224T095856656590.json`
