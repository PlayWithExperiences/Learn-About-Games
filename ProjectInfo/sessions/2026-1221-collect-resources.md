# 2026-12-21 收集端：图文 17+3，来源核对 17/17，视频阶段无候选

决策：無涘（既有长期授权）｜记录：DSH（scheduled collect-resources-about-game）

| 项目 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单启用），候选 2454，当日已 claim 0，剩余 20 |
| 图文 | claim 20/20；ledger **ready 17、failed 3**；远端交付 17/17、合同复核 17/17、独立来源核对 17/17；产物远端字节校验 51/51 |
| 视频 | `no_candidate`（0 ready / 0 failed）：计划仅 1 条材料且已有 ready 视频记录；未领取、未生成、未耗视频额度 |
| 清理 | 首次 `ls-remote` 超时保留全部；一次有界重试成功，清理 119 份已核对副本 / 1,001,172,992 allocated bytes，0 issues |

未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。交付只表示进入 AI-Life-Mentor 的持久化收件箱队列，等待消费端处理。

## 预检与就绪

- 07:40 前运行脚本只读预检（`preflight --limit 20`）并留存本轮 `preflight.json`：2454 个候选、`order=library`、当日 claim 0、返回 20 条。
- 复用隔离画像的 headed Chrome（未用 headless），CDP 9223，`LAG_BROWSER_TTL_SECONDS=43200`。首轮 Studio 探针即时超时，等待重试后通过：Studio 面板 true、10 个新建控件、1219 张卡（187 张视频卡）、deck/chat 可用、无登录提示、徽标 ULTRA。证据见 `browser-readiness.json` 及各 `probe-*.json`。
- 领取前核对候选与 364 个既有来源，无候选误命中旧来源。末次 Studio 列表为 1276 张卡，来源 383 个（较开始时 +19，与成功导入的 claim 数一致）。

## 驱动分段（19 次驱动调用）

19 次驱动调用共 20 条 claim，最终 17 ready + 3 failed。18 次 claim 前 `studio-read` 阻断均为 rc=3、未耗 claim；对应候选都在之后的调用中被领取。

| 轮 | 窗口（+0800） | claim | ready | failed | 段末 claim 前阻断 |
| ---: | --- | ---: | ---: | ---: | --- |
| 1 | 07:43:09-08:04:53 | 1 | 1 | 0 | `youtube-P6FcpDCVvJQ` |
| 2 | 08:06:38-08:28:01 | 1 | 1 | 0 | `youtube-x30j-PUN1G4` |
| 3 | 08:29:48-08:51:41 | 1 | 1 | 0 | `youtube-f4Hdyl0avz8` |
| 4 | 08:53:29-08:57:59 | 1 | 0 | 1 | `youtube-BRY34dLx0d0` |
| 5 | 09:29:56-09:51:53 | 1 | 1 | 0 | `youtube-hB_amv0ptA0` |
| 6 | 09:53:42-10:53:08 | 2 | 0 | 2 | `youtube-jiprNjlP1JM` |
| 7 | 10:54:52-11:15:30 | 1 | 1 | 0 | `youtube-RLh7xO-LRy4` |
| 8 | 11:17:14-11:37:37 | 1 | 1 | 0 | `youtube-NhMDTxnzQuA` |
| 9 | 11:39:19-12:01:28 | 1 | 1 | 0 | `youtube-4jCKkwNfmvs` |
| 10 | 12:03:16-12:24:26 | 1 | 1 | 0 | `youtube-nDnAg7GCrKA` |
| 11 | 12:26:14-12:47:48 | 1 | 1 | 0 | `youtube-L4-KoapvUcs` |
| 12 | 12:49:45-13:11:50 | 1 | 1 | 0 | `youtube-pdJ-1i3cbng` |
| 13 | 13:13:57-13:36:10 | 1 | 1 | 0 | `youtube--OfmPhYXrxY` |
| 14 | 13:38:11-14:00:49 | 1 | 1 | 0 | `youtube-pUZALwT2aIg` |
| 15 | 14:02:53-14:25:45 | 1 | 1 | 0 | `youtube-p53chylGfok` |
| 16 | 14:27:49-14:49:00 | 1 | 1 | 0 | `youtube-Rz2cNWVLncI` |
| 17 | 14:51:05-15:14:03 | 1 | 1 | 0 | `youtube-33ErZIQ7AGI` |
| 18 | 15:16:12-15:39:05 | 1 | 1 | 0 | `youtube-3zBMljJid5U` |
| 19 | 15:41:14-16:02:47 | 1 | 1 | 0 | —（下一条预检 `daily_limit_reached`） |

- 驱动日志 21 条 `ITEM_FAIL` = 3 条已 claim 候选失败 + 18 条 claim 前 Studio 读取阻断，不是 21 条候选失败；ledger 只计 20 条 claim（17 ready、3 failed）。
- 最后一条 `youtube-3zBMljJid5U` 于 16:02:42 ready；驱动 16:02:47 报 `BATCH_STOP status=daily_limit_reached`；supervisor 第 16 轮 16:03:04 复核预检 `daily_limit_reached` 后停止。复检 `preflight-after-batch.json`：`claimed_today=20`, `remaining_today=0`。

## 已交付 ready（17/17）

清单、MindMap 深度与独立核对行见 `ready-verification.json`；全部 `contract_version=2`、`producer_status=ready`。交付到 AI-Life-Mentor `origin/main`（核对 tip `d1f2f50ee4b11d2d6876633b9428595f8d6f528f`），逐条 `git show origin/main:<path>` 回读字节与本地 ready JSON SHA-256 一致（17/17）。资料仍是待消费，不表示已写入 PKM。

| resource_id | 标题 | ready 文件（相对 Mentor 根） | 导图层深 |
| --- | --- | --- | ---: |
| `youtube-pCg6mldsWWs` | Working at the Heart of the Team Part TWO! | `notebooklm-resources/2026-1221-0803-production-iteration.json` | 3 |
| `youtube-P6FcpDCVvJQ` | Beyond Bots: Making Machine Learning Accessible and Useful | `notebooklm-resources/2026-1221-0826-systems-mechanics.json` | 3 |
| `youtube-x30j-PUN1G4` | Art Directing VFX for Stylized Games | `notebooklm-resources/2026-1221-0849-design-fundamentals.json` | 3 |
| `youtube-BRY34dLx0d0` | GDC Plays GDCA Nominee Outer Wilds with Loan Verneau and Wesley Martin | `notebooklm-resources/2026-1221-0950-practitioner-interviews-podcasts.json` | 3 |
| `youtube-jiprNjlP1JM` | Creating a Development Culture that Embraces Change | `notebooklm-resources/2026-1221-1113-collaboration-teams.json` | 3 |
| `youtube-RLh7xO-LRy4` | The Art of FAITH: Horror at 192x160 Pixels | `notebooklm-resources/2026-1221-1135-narrative-expression.json` | 3 |
| `youtube-NhMDTxnzQuA` | The Holy Grail of Multiplayer Level Design: Casual and Competitive Maps | `notebooklm-resources/2026-1221-1159-level-spatial-design.json` | 3 |
| `youtube-4jCKkwNfmvs` | Squeezing into the Industry: How a Couple African Kids Made a Video Game | `notebooklm-resources/2026-1221-1222-criticism-values-history.json` | 3 |
| `youtube-nDnAg7GCrKA` | Social Media Influencers and Non-Traditional Marketing: Legal Pitfalls and Loopholes | `notebooklm-resources/2026-1221-1246-career-industry-practice.json` | 3 |
| `youtube-L4-KoapvUcs` | Art Direction Bootcamp: Pantalones! Things I Wished I knew Prior to Becoming an Art Director | `notebooklm-resources/2026-1221-1310-leadership-creative-direction.json` | 3 |
| `youtube-pdJ-1i3cbng` | How to Use Machine Learning, Live Telemetry Analysis, and Computer Vision to Manage Communities | `notebooklm-resources/2026-1221-1334-research-player-experience.json` | 4 |
| `youtube--OfmPhYXrxY` | A/B Testing for Game Design Iteration: A Bayesian Approach | `notebooklm-resources/2026-1221-1359-playtesting.json` | 3 |
| `youtube-pUZALwT2aIg` | Why Forums Can Be Great for Indie Community and Discoverability | `notebooklm-resources/2026-1221-1424-chinese-industry-cross-discipline.json` | 3 |
| `youtube-p53chylGfok` | Don't You Dare Say Showstopper: Bootstrapping Your Own QA Team | `notebooklm-resources/2026-1221-1447-production-iteration.json` | 3 |
| `youtube-Rz2cNWVLncI` | Massive Crowd on Assassin's Creed Unity: AI Recycling | `notebooklm-resources/2026-1221-1512-systems-mechanics.json` | 3 |
| `youtube-33ErZIQ7AGI` | The Making of the Xbox Adaptive Controller | `notebooklm-resources/2026-1221-1537-design-fundamentals.json` | 3 |
| `youtube-3zBMljJid5U` | Games as a Service is Dead | `notebooklm-resources/2026-1221-1602-balance-economy.json` | 3 |

## 来源、合同与产物独立核对（17/17）

- **来源归属**：逐条用 catalog 的 `video_id` 查询 YouTube oEmbed 实际标题，与 ready JSON 的 `title/source.video_id/source.url` 和隔离日志 `[isolate-source].kept` 比对。17/17 完全一致，且 `[import-source].reused=false`；6 条导入瞬间是 URL 占位标题，随后解析成正确 YouTube 标题再隔离，未误认或误复用来源。摘要或边界中均有当前标题，未见上轮式的跨年同名误配。
- **合同**：17/17 `contract_version=2`、`producer_status=ready`、摘要/边界/来源非空、三项资产为 https；思维导图 `expansion_verification` 均为 NotebookLM 查看器「全部展开」、`observed_depth` 3–4、`collapsed_node_count=0`、`render_stable=true`。
- **远端产物**：从公开图床逐一取回 51 个产物 URL（每份 3 件），SHA-256 全部与本地导出文件一致（51/51）；信息图 17 张均为 PNG 2720×1530 横向；导图 17 张均为 PNG 2664 宽；PPTX 17 份 zip/Python-pptx 可打开，9–15 页，逐页登记 macOS Vision OCR：17/17 含中文页面（总识别中文 36,742 字符）。OCR 只作页面实际内容的辅助证据，不替代原合同。

## 失败条目（3 条，均按 producer 记 failed，未自动重试）

| resource_id | 阶段 | claimed_at → failed_at（+0800） | 可核查原因 |
| --- | --- | --- | --- |
| `youtube-f4Hdyl0avz8` | `import-source` | 08:53:33 → 08:56:39 | `nblm-add-youtube.cjs` 退出 1；`ADD_SOURCE_FAIL: source did not appear within 180s`；`SOURCES_AFTER: []`。随后浏览器检查出现 `location=unsupported`，见下节。 |
| `youtube-hB_amv0ptA0` | `generation` | 09:53:46 → 10:43:43 | 演示文稿卡 2700 s 未就绪；`no card of this type appeared; cards=0 after 8 forced studio refresh(es)`；最后一次读取为 `STUDIO_LIST_FAIL: cdp timeout Runtime.evaluate`。 |
| `youtube-COw9RObiK7c` | `export` | 10:44:02 → 10:52:00 | 导图展开后 `MINDMAP_FAIL: depth 2 below root, need >= 3`；记录 `EXPAND: clicked`、`contentNodes=21`、`expandAffordances=0`、`columns=3`、`renderStable=true`。 |

失败条目的部分已生成产物留在工作本，不计 ready；3 条重跑须本人明确授权，使用 producer `retry` 才允许保留旧尝试并重新计入当日 claim。

## 运行级事件

1. **Studio/CDP 退化与重建**：18 次在成功条目之后的下一条 claim 前读取 Studio 列表出现 `STUDIO_LIST_FAIL: cdp timeout Runtime.evaluate`（rc=3、未耗 claim）。运行级 supervisor 重开 headed Chrome 后每次恢复，18 个被挡候选均在之后的驱动调用中领取成功。未改共享管线或挑战流程。
2. **代理出口地区变化导致 NotebookLM 阻断（约 08:58–09:30）**：08:56:39 上表第 1 条失败；08:58:16 重开 headed Chrome 后页面落到 `https://notebook.google/?location=unsupported`（Gemini Notebook 营销页）。09:04–09:15 只读核对系统现有代理出口为香港，`notebook.google.com` 返回 302；未改代理、账号、端点或任何系统网络设置。09:28:23 同代理出口为东京；09:28:28 重启同一隔离画像的 headed Chrome，09:29:56 Studio 就绪，09:30:00 恢复下一条领取。此后 16 条 claim 全部在当日内跑完并触及 20 次上限。
3. **视频驱动首跑缺少浏览器**：基本批次收尾时浏览器进程已关闭，首次 `run-learning-video-batch.mjs --max 20` 在驱动连接 CDP 9223 时退出 1（`VIDEO_BATCH_FAIL: fetch failed`）。以同一隔离画像重新启动 headed Chrome 并做只读探针后重跑，退出 0。

## 视频阶段（可选私人学习，已开启策略）

- 读完 `references/pwe-learning-video.md`，`learning/plan.json` 的 `media_policy.video.enabled=true`；计划仅 1 条材料 `source:https://www.youtube.com/watch?v=2RPdqg5fiz8`（Venba），已有 ready 视频记录 `venba-video-20261110.json`。按技能不按入库顺序补选，故 `no_candidate`。
- 就绪探针（headed、隔离画像、CDP 9223；首次 Studio 读取超时后等 15 s 重试通过）：面板 true、10 个新建控件、1276 卡含 187 张视频卡、视频概览控件 1 个且可见可用、deck/chat 可用、ULTRA、无登录提示。
- 注册器 `next` 返回 `{"ok":true,"status":"no_candidate","candidate":null}`；重跑 `node automation/run-learning-video-batch.mjs --max 20` 退出 0，记录 `[no-candidate] ... [done] {"ready":0,"failed":0,"stop_reason":"no_candidate",...}`。本轮视频 0 ready / 0 failed，未领取、未生成、未消耗视频额度；未读到界面用量百分比。

## 清理

- 16:12:56 首次 `prune-delivered-notebooklm.py --apply` 报 `git ls-remote IMGStorage` 30 s 超时，按工具规则保留全部媒体，写失败回执 `retention-20261221T161256030105.json`。
- 16:13:34 仅对同一清理命令使用进程级现有本机代理环境变量重试成功：核对 AI-Life-Mentor `mentor_commit=d1f2f50...`、IMGStorage `artifact_commit=7ec318f...` 后，清除 119 份已核验副本、合计 1,001,172,992 allocated bytes，`issues=[]`，回执 `retention-20261221T161334262500.json`。未删报告、ledger、失败/未交付文件、浏览器资料或临时克隆；浏览器进程已关闭。

## 待本人决定

- 本轮 3 条 failed 是否授权重跑；工作本现 1276 卡 / 383 来源，是否轮换或拆分；Studio/CDP 在 ready 后频繁阻塞是否继续排查。
- 上轮遗留 `youtube-7LU0h2mJEtc` 的消费端隔离及是否重采、`title_matches` 年份校验是否获准修改，仍待本人定；本轮未改共享管线、未改历史记录。

## 证据

- 批次报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261221T0740-scheduled/batch-report.json`
- 同目录：`preflight.json`、`preflight-after-batch.json`、`browser-readiness.json`、`probe-*.json`、`page-evidence.json`、`batch-supervisor.log`、`launch*.log`
- 视频：`video-readiness.json`、`video-studio-probe.json`、`video-page-evidence.json`、`video-next.json`、`video.log`、`video.err`
- 独立核对：`ready-verification.json`、`verify-ready.out`、`ocr-evidence/`、`notebook-sources-before-run.json`、`notebook-sources-after-run.json`
- 清理：`prune.out`、`prune.err`、`prune-retry1.out`、`prune-retry1.err` 及上述两份状态库 `retention-*.json`
