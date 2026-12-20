# 2026-12-20 收集端：图文 15+5（其中 1 条来源误配），视频阶段无候选

决策：無涘（既有长期授权） ｜ 记录：DSH（scheduled collect-resources-about-game）

| 项目 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单启用），候选 2454，当日已 claim 0，剩余 20 |
| 图文 | claim 20/20；ledger **ready 15、failed 5**；远端交付 15/15、合同复核 15/15；**来源核对仅 14/15**：`youtube-7LU0h2mJEtc` 来源误配，待隔离、不可消费 |
| 视频 | `no_candidate`（0 ready / 0 failed），未领取、未生成、未耗视频额度 |
| 清理 | 105 份已验证副本 / 859,803,648 字节，回执 `retention-20261220T143856216525.json`，0 issues（一次成功） |

未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。LAG 主分支本轮只提交本报告与进度更新（文档推送会自动触发站点部署；结论写入本轮本地 `batch-report.json`）。

## 预检与就绪

- 07:40 预检 `scripts/notebooklm_producer.py preflight --limit 20` 存本轮 `preflight.json`：候选 2454，当日 claim 0，`order=library`，20 条候选按公共库清单顺序领取。
- 07:43 就绪检查（不耗 claim）：headed Chrome + 隔离画像 `~/.local/state/learn-about-games/browser-profile`，CDP 9223，`LAG_BROWSER_TTL_SECONDS=43200`，`LAG_CHROME_ARGS=--disable-features=LocalNetworkAccessChecks`。Studio 面板 true / 10 个新建按钮 / 1162 卡（其中 187 张视频卡）；deck「立即生成」可用；Chat composer 可用；页面 `ready_state=complete`、无登录提示、徽标 ULTRA → `available`。证据 `browser-readiness.json`、`probe-*.json`、`page-evidence.json`。

## 运行分段（驱动 19 段、监督轮次 20 轮、两段监督脚本）

| 段 | 窗口（+0800） | claim | ready | failed | 段末 claim 前阻断（未耗 claim） |
| ---: | --- | ---: | ---: | ---: | --- |
| 1 | 07:43:15-08:04:35 | 1 | 1 | 0 | `youtube-TCf1GdRrerw` |
| 2 | 08:06:09-08:25:51 | 1 | 1 | 0 | `youtube-vH40oLUJ-d8` |
| 3 | 08:27:28-08:49:02 | 1 | 1 | 0 | `youtube-7LU0h2mJEtc` |
| 4 | 08:50:55-09:07:41 | 1 | 1 | 0 | `youtube-3LUlcTKQ-4Y` |
| 5 | 09:09:31-09:20:30 | 1 | 0 | 1 | `youtube-j0Bl_nBonos` |
| 6 | 09:22:44-09:44:17 | 1 | 1 | 0 | `youtube-IoQ09lKCod0` |
| 7 | 09:46:23-10:07:29 | 1 | 1 | 0 | `youtube-ledzya1YVSg` |
| 8 | 10:09:19-10:34:50 | 2 | 1 | 1 | `youtube-xvDVu4NmIKU` |
| 9 | 10:36:44-10:58:27 | 1 | 1 | 0 | `youtube-O1zP6yJjc1o` |
| 10 | 11:00:19-11:24:16 | 1 | 1 | 0 | `youtube-xQllWnWrBro` |
| 11 | 11:26:16-11:46:30 | 1 | 1 | 0 | `youtube-W64fwW3Xg7s` |
| 12 | 11:48:44-12:09:43 | 1 | 1 | 0 | `youtube-0b6_nLvlEuw` |
| 13 | 12:11:53-12:33:31 | 1 | 1 | 0 | `youtube-edkn7rh22ss` |
| 14 | 12:35:44-12:49:59 | 1 | 1 | 0 | `youtube-nPaEUYZsFak` |
| 15 | 12:53:17-13:09:43 | 1 | 0 | 1 | `youtube-zctUBJ-kBe8` |
| 16 | 13:11:45-13:32:06 | 1 | 1 | 0 | `youtube-a09vnDjmY_E` |
| 17 | 13:34:04-13:56:35 | 1 | 1 | 0 | `youtube-KbFs9ghIIEI` |
| 18 | 14:00:28-14:15:00 | 1 | 0 | 1 | `youtube-RCk0bipJx84` |
| 19 | 14:18:45-14:34:02 | 1 | 0 | 1 | `daily_limit_reached` |

- 合计 claims 20 与预检 20 条候选逐一对应；无重复、无缺漏；第 19 段最后一条 `RCk0bipJx84` 于 14:33:56 failed(export)，驱动 14:34:02 报 `BATCH_STOP status=daily_limit_reached`；supervisor round 20 于 14:34:19 复核 preflight=`daily_limit_reached` 后停止。
- **Studio/CDP 退化规律**：每条 ready 产物的导出/上传/交付之后，下一条的 claim 前 `studio-list` 读取都会 `STUDIO_LIST_FAIL: cdp timeout Runtime.evaluate`（rc=3，未耗 claim）；supervisor 重开 headed Chrome 后恢复。共 **18 次 claim 前阻断、18 次 supervisor 重开浏览器**（rounds 2–19 每次均 `browser ready`），18 个被挡候选随后全部在后续轮次领取成功。驱动内置的「每 6 条重开」本轮从未触发（单次驱动最多 2 条）。
- 驱动日志 23 条 `ITEM_FAIL` = 5 条已 claim 候选失败 + 18 条 claim 前 `studio-read` 阻断，不是 23 条候选失败。
- 第一段监督脚本（`supervise.sh`，seq 1..16）于 13:32:23 在 round 16 后正常退出；当时 preflight 仍 `ready_to_claim`（剩余 3）。随即启动同环境的第二段（`supervise2.sh`，rounds 17..32，13:32:33 开始）继续，直至第 20 轮 `daily_limit_reached`。此为同一批次内的运行续接，未改共享管线。
- 日志未见 429/配额/限流消息；停止只因当日 20 次 claim 用尽。

## 交付与合同（15/15）

- 15 份 ready 全部写入 AI-Life-Mentor `notebooklm-resources/`，并推到 `origin/main`；逐份 `git show origin/main:<path>` 回读字节与本地 sha256 一致（15/15）。
- 合同复核 15/15：`contract_version=2`、`producer_status=ready`、`content_summary`/`boundary`/`source.url` 非空、三项资产 https 链接齐全、思维导图 `expansion_verification.method=notebooklm-viewer`、`action=全部展开`、`observed_depth` 3–4、`collapsed_node_count=0`。
- **但合同通过不等于来源正确**，见下一节来源核对：仅 14/15 来源归属正确。

| resource_id | 视频标题 | ready 文件 | 导图深度 | 来源核对 |
| --- | --- | --- | ---: | --- |
| `youtube-kAfb0yx07Po` | Workflow Driven Tools Design | `notebooklm-resources/2026-1220-0802-production-iteration.json` | 3 | 通过 |
| `youtube-TCf1GdRrerw` | Winding Road Ahead: Designing Utility AI with Curvature | `notebooklm-resources/2026-1220-0824-systems-mechanics.json` | 3 | 通过 |
| `youtube-vH40oLUJ-d8` | More Feelings, Fewer Features: Showcasing Your Indie Game Through Messaging and Video | `notebooklm-resources/2026-1220-0847-design-fundamentals.json` | 3 | 通过 |
| `youtube-7LU0h2mJEtc` | 2020 Independent Games Festival & Game Developers Choice Awards | `notebooklm-resources/2026-1220-0905-practitioner-interviews-podcasts.json` | 3 | **不通过：误用 2021 年颁奖礼来源** |
| `youtube-j0Bl_nBonos` | Middle-earth: Shadow of War: Creating Multi-Character Combat Animations | `notebooklm-resources/2026-1220-0942-game-feel-feedback.json` | 3 | 通过 |
| `youtube-IoQ09lKCod0` | Bridging Community Divides in Cross-Platform MMOs | `notebooklm-resources/2026-1220-1005-collaboration-teams.json` | 3 | 通过 |
| `youtube-rf4VaRldwOY` | Procedural Regeneration: Matching the World to the Player | `notebooklm-resources/2026-1220-1033-level-spatial-design.json` | 4 | 通过 |
| `youtube-xvDVu4NmIKU` | Illustrating Tamriel: Creating Key Art for The Elder Scrolls Online | `notebooklm-resources/2026-1220-1056-narrative-expression.json` | 3 | 通过 |
| `youtube-O1zP6yJjc1o` | Game Studio Leadership: You Can Do It | `notebooklm-resources/2026-1220-1122-leadership-creative-direction.json` | 3 | 通过 |
| `youtube-xQllWnWrBro` | GDC Summer Live Podcast - Day 1 | `notebooklm-resources/2026-1220-1144-criticism-values-history.json` | 3 | 通过 |
| `youtube-W64fwW3Xg7s` | Ask Me Anything: Unionizing the Games Industry Q&A with Kevin Agwaze | `notebooklm-resources/2026-1220-1208-career-industry-practice.json` | 3 | 通过 |
| `youtube-0b6_nLvlEuw` | Skill-Building Series: Emotion in Game Design (A UX Perspective) | `notebooklm-resources/2026-1220-1231-research-player-experience.json` | 3 | 通过 |
| `youtube-edkn7rh22ss` | GDC 2018 Flash Forward: Playtesting VR: Brownboxing, Spycams, and Fuzzy Rugs | `notebooklm-resources/2026-1220-1248-playtesting.json` | 3 | 通过 |
| `youtube-zctUBJ-kBe8` | The Power of an Embedded Community Platform to Inform, Engage, Educate and Retain | `notebooklm-resources/2026-1220-1330-production-iteration.json` | 3 | 通过 |
| `youtube-a09vnDjmY_E` | Virtual Insanity: Meta AI on Assassin's Creed: Origins | `notebooklm-resources/2026-1220-1354-systems-mechanics.json` | 3 | 通过 |

来源核对方法：把每条 ready 的驱动日志 `[isolate-source].kept` 与该 catalog video_id 的 YouTube oEmbed 实际标题比对，并核对生成摘要/边界/幻灯片卡标题。14 条完全一致；1 条不一致（下节）。

## 来源误配（重要，需人工处置）

- **对象**：`youtube-7LU0h2mJEtc`（catalog 标题「2020 Independent Games Festival & Game Developers Choice Awards」，实际 YouTube 标题同）。ready 文件 `notebooklm-resources/2026-1220-0905-practitioner-interviews-podcasts.json` 已随常规交付推到 AI-Life-Mentor `origin/main`。
- **事实**：
  - 08:51 领取后，`[import-source]` 记录 `{"imported_title": "The 2021 Independent Games Festival and Game Developers Choice Awards", "reused": true}`（驱动日志第 154 行），未导入本候选的新来源；`[isolate-source]` 保留的是该 2021 年来源（第 155 行）。
  - 该来源是 2026-12-13 失败尝试 `youtube-i2su2NAjm9o`（标题「The 2021 Independent Games Festival and Game Developers Choice Awards」）导入后留在工作本的；其 ledger 仍为 failed（`isolate-source`: ISOLATE_ERROR cdp timeout）。
  - YouTube oEmbed：`7LU0h2mJEtc` = 「2020 Independent Games Festival & Game Developers Choice Awards」；`i2su2NAjm9o` = 「The 2021 Independent Games Festival and Game Developers Choice Awards」。两者是不同视频。
  - 交付 JSON 的 `content_summary` 写的是「第 23 届独立游戏节（IGF）颁奖礼与第 21 届游戏开发者选择奖（GDCA）」（2021 年届次）；幻灯片卡标题为「2021 GDC与IGF游戏设计蓝图」；`boundary` 自己写明唯一来源是《The 2021 Independent Games Festival and Game Developers Choice Awards》，并说提问里的 `watch?v=7LU0h2mJEtc` 并未出现在转写正文中。
  - 工作本现有 364 个来源，含 2021 年颁奖礼来源，不含 2020 年颁奖礼来源。
- **根因线索**：`source_identity_ok` 的 `title_matches` 对这两条标题判定为同一来源：token 重合 7/8 = 0.875，归一化字符相似度 0.923（仅年份 2020/2021 不同）。该函数不强制年份一致，导致系列同名不同年份视频被复用。
- **处置现状**：本轮未自动重试、未改 ledger 的 ready 状态、未改已交付 JSON（producer 没有把 ready 改回的原子接口；例行远端写入也只授权了单条交付，未授权消费端 quarantine）。报告在 `source_attribution_audit`、`source_attribution_defect` 中把该资产标为「不可消费」。
- **建议下一步（需本人决定/授权）**：在 AI-Life-Mentor 消费端把 `notebooklm-resources/2026-1220-0905-practitioner-interviews-podcasts.json` 标 `delivery_status: "quarantined"` 并写 `delivery_reason`，避免 Daily Check-in 选入 PKM；是否重采该视频、以及是否修 `title_matches` 的年份校验，均待授权。本轮未改共享管线。

## 失败归类（5 条，均由 producer 记 failed，未自动重试）

- `export` ×4：
  - `youtube-3LUlcTKQ-4Y`（Lessons from Duolingo: How to Turn Good Intentions Into Good Numbers）：思维导图导出 `MINDMAP_FAIL: cdp timeout Runtime.evaluate`。
  - `youtube-nPaEUYZsFak`（Real-Time Data Processing for Multiplayer Online Games）：演示文稿导出 `DECK_FAIL: cdp timeout Runtime.evaluate`。
  - `youtube-KbFs9ghIIEI`（Solving an Invisible Problem: Designing for Color-Blindness in Games）：思维导图导出 `MINDMAP_FAIL: cdp timeout Runtime.evaluate`。
  - `youtube-RCk0bipJx84`（GDC Plays GDCA Nominee Baba Is You with Arvi Teikari）：演示文稿导出 `DECK_FAIL: cdp timeout Page.enable`。
- `isolate-source` ×1：
  - `youtube-ledzya1YVSg`（9 Takeaways from Duelyst: From Tabletop to Digital Game）：`ISOLATE_FAIL: keep target matched 0 sources, expected exactly 1; total 352; near matches: []`。

失败条目的部分已生成产物仍留在工作本；均未计 ready、未自动重试。

## 视频阶段

- `media_policy.video.enabled = true`。计划 `learning/plan.json` 只有 1 条材料：Venba 叙事（`source:https://www.youtube.com/watch?v=2RPdqg5fiz8`，资源 `notebooklm-resources/2026-1108-0811-narrative-expression.json`），已有 `venba-video-20261110.json`（`status=ready`）。
- 14:35 重开 headed Chrome 做就绪探针：首轮立即采样时 Studio 列表与 deck 探针 `cdp timeout Runtime.evaluate`；等待 15 秒后重试全部通过：Studio 面板 true / 10 个新建按钮 / 1219 卡，其中 187 张视频卡；「视频概览」控件 1 个、可见且可用；deck 可立即生成、Chat composer 可用、无登录提示、徽标 ULTRA。证据 `video-readiness.json`、`video-studio-probe.json`、`video-readiness-evidence.json`、`video-page-evidence.json`、`video-deck-probe.json`、`video-chat-probe.json`。
- 注册器 `learning-video.mjs next` 返回 `{"ok":true,"status":"no_candidate","candidate":null}`（`video-next.json`）。按技能执行 `node automation/run-learning-video-batch.mjs --max 20`，输出 `[no-candidate] {"status":"no_candidate"}` / `[done] {"ready":0,"failed":0,"stop_reason":"no_candidate",...}`（`video.log`）。原因：唯一计划材料已有视频记录，技能禁止改按最近入库顺序补选；没有领取、没有生成、没有消耗视频额度。本轮未读到界面用量百分比，未见配额提示。

## 清理

- 一次 `prune-delivered-notebooklm.py --batch-dir <本轮 runs 目录> --apply`（14:38:56）成功：核对 AI-Life-Mentor 远端 `mentor_commit=a7c3afe50fda8a54fbcbd5fd26f40592ba5f5946` 与 IMGStorage `artifact_commit=6aaf09e0d9ee85603323cc59c2bd0882190cdc5b` 后，删除 105 份已验证媒体副本 / 859,803,648 字节，0 issues；回执 `~/.local/state/learn-about-games/notebooklm-daily/retention-20261220T143856216525.json`（`prune.out`）。
- 报告、账本、浏览器资料、失败与未交付文件继续保留。删除前 `prune` 先要求批次报告已写完：本轮先跑 `build-report.py` 生成初始报告，清理后再重建并追加叙述字段。

## 未修的缺陷与下一步

- **来源误配（新增）**：`youtube-7LU0h2mJEtc` 的 ready 已交付但来源错误；需要消费端隔离（`delivery_status: quarantined` + `delivery_reason`）与本人决定是否重采；同时建议给 `title_matches`/`source_identity_ok` 增加年份等身份硬校验，避免同名系列跨年复用（需授权改共享管线）。
- 5 条 failed 的重跑需本人显式授权（经 producer `retry` 保留旧失败记录并重新计入当日 claim 上限）；本轮未调用 `retry`。
- 工作本已 1219 卡（187 张视频卡）、364 个来源；是否轮换待本人决定。本轮 Studio/CDP 退化表现为每条 ready 后下一次 claim 前 `studio-read` cdp timeout（18 次，重开即恢复）；4 条导出失败中的 3 条为 cdp timeout，`isolate-source` 1 条为来源面板 0 匹配；均未改共享管线。
- 14 条来源核对通过的 ready 已进入 AI-Life-Mentor 的持久化消费队列（尚未写 PKM）；整批的 `ready` 15 中包含 1 条待隔离资产，请勿把 15 当作全部可消费。

## 证据

- 批次报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261220T0740-scheduled/batch-report.json`
- 预检原始响应：同目录 `preflight.json`（stderr `preflight.err`）
- 就绪证据：同目录 `browser-readiness.json`、`probe-studio.json`、`probe-deck.json`、`probe-chat.json`、`page-evidence.json`
- 运行日志：同目录 `batch-supervisor.log`、`launch.log`、`launch-video.log`、`supervise.sh`、`supervise2.sh`
- 视频阶段证据：同目录 `video.log`、`video.err`、`video-next.json`、`video-readiness.json`、`video-studio-probe.json`、`video-readiness-evidence.json`、`video-page-evidence.json`、`video-deck-probe.json`、`video-chat-probe.json`
- 交付/合同/来源核对：同目录 `ready-verification.json`、`ready-source-title-audit.json`、`source-identity-defect.json`、`source-identity-oembed.json`、`notebook-sources-after-run.json`
- 清理：`~/.local/state/learn-about-games/notebooklm-daily/retention-20261220T143856216525.json`、同目录 `prune.out`
- 逐条条目目录：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-12-20T*`（媒体副本已清理，保留 report/result/summary/boundary）
