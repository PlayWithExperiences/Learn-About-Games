# 2026-12-18 收集端：图文 7+13，视频阶段无候选

决策：無涘（既有长期授权） ｜ 记录：DSH（scheduled collect-resources-about-game）

| 项目 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单启用），候选 2454，当日已 claim 0，剩余 20 |
| 图文 | claim 20/20；**ready 7、failed 13**；远端交付 7/7；合同复核 7/7 无问题 |
| 视频 | `no_candidate`（0 ready / 0 failed），未领取、未生成、未耗视频额度 |
| 清理 | 49 份已验证副本 / 437,473,280 字节，回执 `retention-20261218T142410529162.json`，0 issues（前两次瞬时远端核对失败已留痕） |

未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。LAG 主分支本轮只提交本报告与进度更新（文档推送会自动触发站点部署；结论写入本轮本地 `batch-report.json`）。

## 预检与就绪

- 07:40 预检 `scripts/notebooklm_producer.py preflight --limit 20` 存本轮 `preflight.json`：候选 2454，当日 claim 0，`order=library`，20 条候选按公共库清单顺序领取。
- 07:43 就绪检查（不耗 claim）：headed Chrome + 隔离画像 `~/.local/state/learn-about-games/browser-profile`，CDP 9223，`LAG_BROWSER_TTL_SECONDS=43200`，`LAG_CHROME_ARGS=--disable-features=LocalNetworkAccessChecks`。Studio 面板 true / 10 个新建按钮 / 1108 卡；deck「立即生成」可用；Chat composer 可用；页面 `ready_state=complete`、无登录提示、徽标 ULTRA → `available`。证据 `browser-readiness.json`、`probe-*.json`、`page-evidence.json`、`page-state.out`。

## 运行分段（监督脚本共 10 个驱动段）

| 段 | 窗口（+0800） | claim | ready | failed | 段末 claim 前阻断（未耗 claim） |
| --- | --- | ---: | ---: | ---: | --- |
| 1 | 07:43:21–11:19:20 | 9 | 7 | 2 | `youtube-JrTjPxaDJgE`（11:19:20） |
| 2 | 11:21:54–11:33:29 | 1 | 0 | 1 | `youtube-MuScxiDIR5U`（11:33:29） |
| 3 | 11:36:34–12:08:04 | 2 | 0 | 2 | `youtube-OTu_NlUisjY`（12:08:04） |
| 4 | 12:10:22–12:21:59 | 1 | 0 | 1 | `youtube-Fo-238XJaq8`（12:21:59） |
| 5 | 12:25:20–12:54:15 | 2 | 0 | 2 | `youtube-1WeZ3X_HZ6U`（12:54:15） |
| 6 | 12:56:39–13:09:57 | 1 | 0 | 1 | `youtube-dReviFgx9bY`（13:09:57） |
| 7 | 13:13:09–13:26:28 | 1 | 0 | 1 | `youtube-lGPdPZC6Xvk`（13:26:28） |
| 8 | 13:28:57–13:42:36 | 1 | 0 | 1 | `youtube-4OQDLTdhTX8`（13:42:36） |
| 9 | 13:45:10–13:59:03 | 1 | 0 | 1 | `youtube-VAlgoJYz068`（13:59:03） |
| 10 | 14:02:05–14:13:27 | 1 | 0 | 1 | 无；随后 `daily_limit_reached` |

- 合计 claims 9+1+2+1+2+1+1+1+1+1 = 20，和预检 20 条候选逐一对应，无缺漏、无 extra、无重复领取；最后一条 `VAlgoJYz068` 于 14:13:22 结束，驱动 14:13:27 报 `BATCH_STOP status=daily_limit_reached`；supervisor round 11 于 14:13:44 复核 `preflight=daily_limit_reached` 后停止。
- 22 条驱动日志 `ITEM_FAIL` = 13 条已 claim 候选失败 + 9 条 claim 前 `studio-read` rc=3 阻断，并非 22 条候选失败。9 次阻断均为 `pre-claim studio card list could not be read (rc=1): STUDIO_LIST_FAIL: cdp timeout Runtime.evaluate`，未消耗 claim；重开浏览器后同一候选在下一段被领取，随后在制作阶段失败。
- 09:44:58 驱动按每 6 条重开浏览器，09:46:17 恢复（`BROWSER_RESTART_OK`），未影响条目。
- 11:19:38、11:33:46、12:08:22、12:22:17、12:54:32、13:10:15、13:26:46、13:42:54、13:59:21 监督脚本各重开一次 headed Chrome；分别于 11:21:54、11:36:34、12:10:22、12:25:20、12:56:39、13:13:08、13:28:57、13:45:10、14:02:04 面板恢复（共 9 次，另加驱动自身 1 次）。未改共享管线、未自动重试失败候选。

## 交付与合同（7/7）

- 7 份 ready 全部写入 AI-Life-Mentor `notebooklm-resources/`，并推到 `origin/main`；逐份 `git show origin/main:<path>` 回读字节与本地 sha256 一致（7/7）。
- 合同复核 7/7：`contract_version=2`、`producer_status=ready`、`content_summary`/`boundary`/`source.url` 非空、三项资产 https 链接齐全、思维导图 `expansion_verification.method=notebooklm-viewer`、`action=全部展开`、`observed_depth` 3–4、`collapsed_node_count=0`。

| resource_id | 视频标题 | ready 文件 | 导图深度 |
| --- | --- | --- | ---: |
| `youtube-IjQWRjWZGn0` | Shading the World of Anthem | `2026-1218-0802-production-iteration.json` | 4 |
| `youtube-mPtrUFDZzWI` | Rocket Man: Creating Flight for Anthem | `2026-1218-0822-systems-mechanics.json` | 3 |
| `youtube-4m-_WTKd8rE` | Aesthetic Driven Development: Choosing Your Art Before Making a Game | `2026-1218-0841-design-fundamentals.json` | 3 |
| `youtube-T55AXQEUybA` | How to Reduce In-Game Inflation by Monitoring Your Economic Systems | `2026-1218-0903-balance-economy.json` | 3 |
| `youtube-bvSO2-6vXI0` | Talking Burnout, Making Art With Drinkbox's Gabby DaRienzo | `2026-1218-0924-practitioner-interviews-podcasts.json` | 3 |
| `youtube-V4rq3vMxgQ0` | Making of ASTRO BOT Rescue Mission: Reinventing Platformers for VR | `2026-1218-0944-prototyping-experimentation.json` | 3 |
| `youtube-gh3fn0tvyog` | Case Study: Ubisoft's Escape Rooms | `2026-1218-1117-level-spatial-design.json` | 3 |

## 失败归类（13 条，均由 producer 记 failed，未自动重试）

- `export` ×10：
  - 思维导图导出 `MINDMAP_FAIL: cdp timeout Runtime.evaluate` ×8：`youtube-JrTjPxaDJgE`（NPCs Have Feelings Too: Verbal Interactions with Emotional Character AI）、`youtube-OTu_NlUisjY`（Adapting: Working in Games with Chronic Illness）、`youtube-Vpe7NqkmnzU`（Moving the Needle: User Research at the End of the Production Cycle）、`youtube-1WeZ3X_HZ6U`（Localization Shenanigans in the Chinese Speaking World）、`youtube-dReviFgx9bY`（Live Ops in Star Wars: Galaxy of Heroes）、`youtube-lGPdPZC6Xvk`（Triage on the Front Line: Improving Mafia III AI in a Live Product）、`youtube-4OQDLTdhTX8`（Baked in Accessibility: How Features Were Approached in Borderlands 3）、`youtube-VAlgoJYz068`（Intelligent Game Design on Rainbow Six Siege）。
  - `youtube-MuScxiDIR5U`（Forging Hardspace: Shipbreaker: Creating Processes for Original IPs）：演示文稿导出 `DECK_FAIL: card not found`（`nblm-export-deck.cjs`）。
  - `youtube-oB1ocMxccCc`（Game Dev Archeology: Unearthing and Preserving Japanese Game History）：三张产物卡已就绪，思维导图展开后 `VERIFY counts [12,12] columns 2 contentNodes 6 expandAffordances 5` → `MINDMAP_FAIL: 5 node(s) still collapsed`。
- `summary` ×2：
  - `youtube-xDRPfTpnHzY`（This Machine Has No Brain, Can It Borrow Yours?）：`EXTRACT_FAIL: expected at least 12 answer(s), saw 11`（`nblm-extract-answer.cjs --min-count=12`）。
  - `youtube-Fo-238XJaq8`（Designing for Multiple Minds: Crafting the Craft of Player Dynamics）：`EXTRACT_FAIL: expected at least 11 answer(s), saw 10`（`nblm-extract-answer.cjs --min-count=11`）。
- `generation` ×1：
  - `youtube-hVRdKoxvruA`（Animating the Main Villain in Marvel's Spider-Man (or "What, I'm Rigging HOW Many Legs?!")）：`stacked_bar_chart card was not ready after 2700s`（无该类型卡出现；9 次强制刷新 Studio 列表后 cards=0，最后读取 `STUDIO_LIST_FAIL: cdp timeout Runtime.evaluate`）。

失败条目的部分已生成产物仍留在工作本；均未计 ready、未自动重试。

## 视频阶段

- `media_policy.video.enabled = true`。计划 `learning/plan.json` 只有 1 条材料：Venba 叙事（`source:https://www.youtube.com/watch?v=2RPdqg5fiz8`，资源 `notebooklm-resources/2026-1108-0811-narrative-expression.json`），已有 `venba-video-20261110.json`（`status=ready`，`resource_id=youtube-2RPdqg5fiz8`，时长 66.45551 s）。
- 重开 headed Chrome 就绪探针：Studio 面板 true / 10 个新建按钮 / 1162 卡，其中 187 张视频卡；「视频概览」控件 1 个、可见且可用；deck 可立即生成、Chat composer 可用、无登录提示、徽标 ULTRA。证据 `video-readiness.json`、`video-studio-probe.json`、`video-readiness-evidence.json`、`video-page-evidence.json`。
- 注册器 `learning-video.mjs next` 返回 `{"ok":true,"status":"no_candidate","candidate":null}`。按技能执行 `node automation/run-learning-video-batch.mjs --max 20`，输出 `[no-candidate] {"status":"no_candidate"}` / `[done] {"ready":0,"failed":0,"stop_reason":"no_candidate",...}`。原因：唯一计划材料已有视频记录，技能禁止改按最近入库顺序补选；没有领取、没有生成、没有消耗视频额度。本轮未读到界面用量百分比，未见配额提示。

## 清理

- 第一次 `prune-delivered-notebooklm.py --apply`（14:19:47）远端核对失败：GitHub API tree 请求 EOF；保留全部媒体，回执 `retention-20261218T141947278239.json`。
- 第二次（14:23:30）失败：`git ls-remote https://github.com/Medill-East/IMGStorage.git refs/heads/master` 30 s 超时；保留全部媒体，回执 `retention-20261218T142330529728.json`。
- 第三次（14:24:10）成功：核对 AI-Life-Mentor 远端 `mentor_commit=6da8fa357fdb939353678aa2ae40369192a92c68` 与 IMGStorage `artifact_commit=87c982633bbd47e75a115785719ce44323d5e462` 后，删除 49 份已验证媒体副本 / 437,473,280 字节，0 issues，回执 `retention-20261218T142410529162.json`。报告、账本、浏览器资料、失败与未交付文件继续保留。三次尝试均写入本轮报告 `prune.attempts`。

## 未修的缺陷与下一步

- 13 条 failed 的重跑需本人显式授权（经 producer `retry` 保留旧失败记录并重新计入当日 claim 上限）；本轮未调用 `retry`。
- 工作本已 1162 卡（187 张视频卡），是否轮换待本人决定；其中持续面板/CDP 退化与导图导出 cdp timeout、演示文稿卡未找到等问题本轮未改共享管线。
- 本轮 7 份交付均已远端核对一致；不写 PKM、不建 Issue、不触发 Daily Check-in、不发布网站内容。

## 证据

- 批次报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261218T0740-scheduled/batch-report.json`
- 预检原始响应：同目录 `preflight.json`（stderr `preflight.err`）
- 就绪证据：同目录 `browser-readiness.json`、`probe-studio.json`、`probe-deck.json`、`probe-chat.json`、`page-state.out`、`page-evidence.json`
- 驱动与监督日志：同目录 `batch-supervisor.log`、`launch.log`、`launch-supervisor.log`、`launch-video.log`
- 视频阶段证据：同目录 `video.log`、`video.err`、`video-next.json`、`video-readiness.json`、`video-studio-probe.json`、`video-readiness-evidence.json`、`video-page-evidence.json`、`video-deck-probe.json`、`video-chat-probe.json`
- 交付/合同复核：同目录 `ready-verification.json`、`batch-report.json` 的 `resource_stage.remote_verification` 与 `contract_check`
- 清理回执：`~/.local/state/learn-about-games/notebooklm-daily/retention-20261218T141947278239.json`、`retention-20261218T142330529728.json`、`retention-20261218T142410529162.json`；输出 `prune.out`
- 逐条条目目录：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-12-18T*`（媒体副本已清理，保留 report/result/summary/boundary）
