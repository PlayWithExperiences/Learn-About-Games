# 2026-12-22 收集端：图文 18+2，来源与产物核对 18/18，视频阶段无候选

决策：無涘（既有长期授权）｜记录：DSH（scheduled collect-resources-about-game）

| 项目 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单启用），候选 2454，当日已 claim 0，剩余 20 |
| 图文 | claim 20/20；ledger **ready 18、failed 2**；远端交付 18/18、合同复核 18/18、独立来源核对 18/18；产物远端字节核对 54/54 |
| 视频 | `no_candidate`（0 ready / 0 failed）：计划仅 1 条材料且已有 ready 视频记录；未领取、未生成、未耗视频额度 |
| 清理 | 首次 `ls-remote` 30 s 超时保留全部；一次有界重试成功，清理 126 份已核对副本 / 1,124,028,416 allocated bytes，0 issues |

未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。交付只表示进入 AI-Life-Mentor 的持久化收件箱队列，等待消费端处理。

## 预检与就绪

- 07:40 前先用只读预检（`preflight --limit 20`）留存 `preflight.json`：2454 候选、`order=library`、当日 claim 0、返回 20 条。`library-order.json` 由 Operator 于 07:10 刷新。
- 本轮复用隔离画像的 headed Chrome，CDP 9223，`LAG_BROWSER_TTL_SECONDS=43200`，`LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"`。首轮页面探针一次 cdp timeout，等待后通过：页面 `ready_state=complete`、正文 175,141 字、徽标 ULTRA、无登录提示；Studio 面板 true、10 个新建控件、1276 张卡（192 张视频卡）；deck 可用、chat 可用。证据见 `browser-readiness.json` 与各 `probe-*` / `page-evidence.json`。
- 开始前来源 383 个，轮末 402 个（+19）；Studio 卡 1276 → 1333（+57：18 条 ready × 3 件 + 1 条失败条目的 3 件产物）。

## 驱动分段（19 次驱动调用）

19 次 `run-notebooklm-batch.sh` 调用共 20 条 claim，最终 18 ready + 2 failed。18 次 claim 前 `studio-read` 阻断均为 rc=3、未耗 claim；对应候选都在之后的调用中被领取。

| 轮 | 窗口（+0800） | claim | ready | failed | 段末 claim 前阻断 |
| ---: | --- | ---: | ---: | ---: | --- |
| 1 | 07:43:48-08:06:36 | 1 | 1 | 0 | `youtube-yG4ChOPyC-4` |
| 2 | 08:08:38-08:31:56 | 1 | 1 | 0 | `youtube-ZLw6Mx5VgaM` |
| 3 | 08:33:52-08:53:42 | 1 | 1 | 0 | `youtube-bce2ZORd-EU` |
| 4 | 08:55:38-09:19:00 | 1 | 0 | 1 | `youtube-g064vF-bPlk` |
| 5 | 09:20:57-09:43:41 | 1 | 1 | 0 | `youtube-W7-gIHOOues` |
| 6 | 09:45:39-10:07:54 | 1 | 1 | 0 | `youtube-yZqLAjKynlU` |
| 7 | 10:09:51-10:30:51 | 1 | 1 | 0 | `youtube-V6CyLZSIhm0` |
| 8 | 10:33:00-10:55:46 | 1 | 1 | 0 | `youtube-DFM5zbekZ7c` |
| 9 | 10:57:38-11:24:03 | 2 | 1 | 1 | `youtube-wHvtALSitbk` |
| 10 | 11:26:04-11:48:25 | 1 | 1 | 0 | `youtube-Z1Fx18cppZk` |
| 11 | 11:50:25-12:13:11 | 1 | 1 | 0 | `youtube-nJParAVA1TM` |
| 12 | 12:15:21-12:37:40 | 1 | 1 | 0 | `youtube-MR2rorssk9c` |
| 13 | 12:39:41-13:03:26 | 1 | 1 | 0 | `youtube-fl9V0U2SGeI` |
| 14 | 13:05:26-13:29:39 | 1 | 1 | 0 | `youtube-pnigQTOig8k` |
| 15 | 13:31:46-13:55:43 | 1 | 1 | 0 | `youtube-4DWdnoLosZ8` |
| 16 | 13:57:55-14:20:38 | 1 | 1 | 0 | `youtube-ZSVREGmO1Xw` |
| 17 | 14:22:52-14:45:35 | 1 | 1 | 0 | `youtube-6nL8rEjhqIk` |
| 18 | 14:47:44-15:11:38 | 1 | 1 | 0 | `youtube-O7H0we_XDes` |
| 19 | 15:13:53-15:35:20 | 1 | 1 | 0 | —（下一条预检 `daily_limit_reached`） |

- 驱动日志 21 条 `ITEM_FAIL` = 18 条 claim 前 studio-read 阻断（未耗 claim）+ 2 条已 claim 候选失败 + 1 条 ready 条目的 deliver 瞬时失败（W7，见下）；ledger 只计 20 条 claim（18 ready、2 failed）。
- 最后一条 `youtube-O7H0we_XDes` 于 15:35:11 ready；驱动 15:35:20 报 `BATCH_STOP status=daily_limit_reached` 并关闭浏览器；supervisor 第 20 轮 15:35:38 复核预检 `daily_limit_reached` 后停止。复检 `preflight-after-batch.json`：`claimed_today=20`、`remaining_today=0`。

## 已交付 ready（18/18）

清单、MindMap 深度与独立核对行见 `ready-verification.json`；全部 `contract_version=2`、`producer_status=ready`。交付到 AI-Life-Mentor `origin/main`（核对 tip `536c349075ce91302644dba598d3abf9b8cfc2cc`），逐条 `git show origin/main:<path>` 回读字节与本地 ready JSON SHA-256 一致（18/18）。资料仍是待消费，不表示已写入 PKM。

| resource_id | 标题 | ready 文件（相对 Mentor 根） | 导图层深 |
| --- | --- | --- | ---: |
| `youtube-bEIX-EQNZuQ` | Cinematic Environment Production for Uncharted 4 | `notebooklm-resources/2026-1222-0804-production-iteration.json` | 3 |
| `youtube-yG4ChOPyC-4` | Beyond Emitters: Shader and Surface Driven GPU Particle FX Techniques | `notebooklm-resources/2026-1222-0830-systems-mechanics.json` | 4 |
| `youtube-ZLw6Mx5VgaM` | GDC19 Flash Forward: Pode, a Rose Painted Adventure | `notebooklm-resources/2026-1222-0852-design-fundamentals.json` | 3 |
| `youtube-g064vF-bPlk` | Dead by Daylight: When Creative and Business Minds Are Cooking with GAAS | `notebooklm-resources/2026-1222-0941-balance-economy.json` | 3 |
| `youtube-W7-gIHOOues` | Dialogue 101 | `notebooklm-resources/2026-1222-1006-game-feel-feedback.json` | 3 |
| `youtube-yZqLAjKynlU` | Untangling Experiments in Split-Mind Design: A Soft Body Postmortem | `notebooklm-resources/2026-1222-1029-prototyping-experimentation.json` | 3 |
| `youtube-V6CyLZSIhm0` | Inspiring Creativity through Internal Game Jams | `notebooklm-resources/2026-1222-1054-collaboration-teams.json` | 3 |
| `youtube-krxmNpqKxtI` | Procedural Islands of 'Dauntless' | `notebooklm-resources/2026-1222-1122-level-spatial-design.json` | 3 |
| `youtube-wHvtALSitbk` | Job Stability, Quality Of Life, Windjammers With Dave Lang - GDC Podcast | `notebooklm-resources/2026-1222-1146-career-industry-practice.json` | 4 |
| `youtube-Z1Fx18cppZk` | Classic Postmortem: GoldenEye 007 | `notebooklm-resources/2026-1222-1211-criticism-values-history.json` | 3 |
| `youtube-nJParAVA1TM` | Why Make Games? Lessons from Frostpunk and This War Of Mine | `notebooklm-resources/2026-1222-1236-leadership-creative-direction.json` | 3 |
| `youtube-MR2rorssk9c` | Data-Driven or Data-Blinded? Uses and Abuses of Analytics in Games | `notebooklm-resources/2026-1222-1301-research-player-experience.json` | 3 |
| `youtube-fl9V0U2SGeI` | Three Statistical Tests Every Game Developer Should Know | `notebooklm-resources/2026-1222-1328-playtesting.json` | 3 |
| `youtube-pnigQTOig8k` | Real Time Rendering for Feature Film: Rogue One | `notebooklm-resources/2026-1222-1354-chinese-industry-cross-discipline.json` | 3 |
| `youtube-4DWdnoLosZ8` | Embracing Ambiguity: How to Do Good Work When You Don't Know What to Do | `notebooklm-resources/2026-1222-1419-production-iteration.json` | 3 |
| `youtube-ZSVREGmO1Xw` | Legacy Games: From Risk to Pandemic to SeaFall & Beyond | `notebooklm-resources/2026-1222-1443-systems-mechanics.json` | 3 |
| `youtube-6nL8rEjhqIk` | The Art of Wonder Boy: The Dragon's Trap | `notebooklm-resources/2026-1222-1509-design-fundamentals.json` | 3 |
| `youtube-O7H0we_XDes` | GDC Plays MechWarrior 5: Mercenaries with Piranha Games' Russ Bullock | `notebooklm-resources/2026-1222-1535-practitioner-interviews-podcasts.json` | 3 |

## 来源、合同与产物独立核对（18/18）

- **来源归属**：逐条用 catalog 的 `video_id` 查询 YouTube oEmbed 实际标题，与 ready JSON 的 `title/source.video_id/source.url` 和隔离日志 `[isolate-source].kept` 比对。18/18 完全一致，且 `[import-source].reused=false`；10 条导入瞬间是 URL 占位标题，随后解析成正确 YouTube 标题再隔离，未误认或误复用来源。摘要或边界中均出现当前标题，未见来源误配。
- **合同**：18/18 `contract_version=2`、`producer_status=ready`、摘要/边界/来源非空、三项资产为 https；思维导图 `expansion_verification` 均为 NotebookLM 查看器「全部展开」、`observed_depth` 3–4、`collapsed_node_count=0`、`render_stable=true`。
- **远端产物**：本轮清理删除了本地已验证副本后，独立核对改为逐一从 ready JSON 的公开图床 URL 下载 54 个产物（每份 3 件，共 414,422,545 B），与 item runner 上传时记录的 git blob sha1 及字节数核对（54/54 一致；W7 的 `uploads` 记录取自其 `result.json` 的 artifacts[].git_blob）。信息图 18 张均为 PNG 2720×1530 横向；导图 18 张均为 PNG 宽 2664；PPTX 18 份 zip/python-pptx 可打开，8–15 页，逐页 macOS Vision OCR：18/18 含中文页面（总识别中文 39,339 字符）。OCR 只作页面实际内容的辅助证据，不替代原合同。

## 失败条目（2 条，均按 producer 记 failed，未自动重试）

| resource_id | 阶段 | claimed_at → failed_at（+0800） | 可核查原因 |
| --- | --- | --- | --- |
| `youtube-bce2ZORd-EU` | `upload` | 08:55:42 → 09:17:25 | 三件产物均已生成并导出（信息图 5,870,294 B、思维导图 886,387 B、演示文稿 18,995,538 B）；信息图与思维导图上传成功，演示文稿上传返回 `HTTP Error 500: Internal Server Error`（本地上传器 PicGo 127.0.0.1:36677）。 |
| `youtube-DFM5zbekZ7c` | `isolate-source` | 10:57:43 → 11:01:56 | `nblm-isolate-source.cjs` 退出 1；`ISOLATE_FAIL: keep target matched 0 sources, expected exactly 1; total 391; near matches: []`；`BEFORE: ["Inspiring Creativity through Internal Game Jams"]`。 |

失败条目的部分已生成产物留在工作本，不计 ready；2 条重跑须本人明确授权，使用 producer `retry` 才允许保留旧尝试并重新计入当日 claim。

## 运行级事件

1. **Studio/CDP 退化与重建**：18 次在成功条目之后的下一条 claim 前读取 Studio 列表出现 `STUDIO_LIST_FAIL: cdp timeout Runtime.evaluate`（rc=3、未耗 claim）。运行级 supervisor 重开 headed Chrome 后每次恢复，18 个被挡候选均在之后的驱动调用中领取成功。未改共享管线。
2. **W7 交付推送瞬时失败，后续推送带上，补跑交付步骤确认**：10:06:19 `youtube-W7-gIHOOues` 已 publish ready（`ready_at=10:06:10`，本地提交 `bd43648e feat: publish NotebookLM resource youtube-W7-gIHOOues`），但推送临时工作树时 `LibreSSL SSL_connect: SSL_ERROR_SYSCALL in connection to github.com:443`（commit d243a53d 未推上）。未重新调用 NotebookLM；后续成功交付的推送把该提交带到 `origin/main`。约 15:36 只重跑该条交付步骤 `publish-notebooklm-resource.sh --resource-file .../2026-1222-1006-game-feel-feedback.json`：退出 0，"已推送且远端回读确认 NotebookLM 资源"，远端 blob 与本地 ready JSON 一致（18/18）。
3. **视频阶段就绪探针**：基本批次结束时驱动关闭浏览器（15:35:20）。以同一隔离画像重开 headed Chrome（CDP 9223、TTL 43200）；首轮页面/视频探针 cdp timeout，等待 15 s 后通过：视频概览控件 1 个且可见可用、页面 complete/ULTRA/无登录提示、Studio 面板 true、10 个新建控件、1333 张卡（191 张视频卡）、deck/chat 可用。未点击生成、未耗额度。

## 视频阶段（可选私人学习，已开启策略）

- 读完 `references/pwe-learning-video.md`，`learning/plan.json` 的 `media_policy.video.enabled=true`；计划仅 1 条材料 `source:https://www.youtube.com/watch?v=2RPdqg5fiz8`（Venba），已有 ready 视频记录 `venba-video-20261110.json`。按技能不按入库顺序补选，故 `no_candidate`。
- 注册器 `next` 返回 `{"ok":true,"status":"no_candidate","candidate":null}`；`node automation/run-learning-video-batch.mjs --max 20` 退出 0，记录 `[no-candidate] ... [done] {"ready":0,"failed":0,"stop_reason":"no_candidate",...}`。本轮视频 0 ready / 0 failed，未领取、未生成、未消耗视频额度；未读到界面用量百分比。

## 清理

- 15:41:32 首次 `prune-delivered-notebooklm.py --apply` 报 `git ls-remote IMGStorage` 30 s 超时，按工具规则保留全部媒体，写失败回执 `retention-20261222T154132256116.json`。
- 15:42:09 仅对同一清理命令使用进程级现有本机代理环境变量重试成功：核对 AI-Life-Mentor `mentor_commit=536c3490...`、IMGStorage `artifact_commit` 后，清除 126 份已核验副本、合计 1,124,028,416 allocated bytes，`issues=[]`，回执 `retention-20261222T154209485049.json`。未删报告、ledger、失败/未交付文件、浏览器资料或临时克隆；驱动浏览器在收尾时关闭。

## 待本人决定

- 本轮 2 条 failed 是否授权重跑（`youtube-bce2ZORd-EU` 上传 500；`youtube-DFM5zbekZ7c` 来源隔离匹配 0）；工作本现 1333 卡 / 402 来源，是否轮换或拆分。
- 上轮遗留 `youtube-7LU0h2mJEtc` 的消费端隔离及是否重采、`title_matches` 年份校验是否获准修改，仍待本人定；本轮未改共享管线、未改历史记录。

## 证据

- 批次报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261222T0740-scheduled/batch-report.json`
- 同目录：`preflight.json`、`preflight-after-batch.json`、`browser-readiness.json`、`probe-*.json`、`page-evidence.json`、`batch-supervisor.log`、`launch*.log`、`deliver-retry-W7.out/.err`
- 视频：`video-readiness.json`、`video-readiness-evidence.json`、`video-page-evidence.json`、`video-studio-probe.json`、`video-deck-probe.json`、`video-chat-probe.json`、`video-next.json`、`video.log`、`video.err`
- 独立核对：`ready-verification.json`、`verify-ready-remote.out`、`verify-ready-remote.err`、`ocr-evidence/`、`notebook-sources-before-run.json`、`notebook-sources-after-run.json`
- 清理：`prune.out`、`prune.err`、`prune-retry1.out`、`prune-retry1.err` 及上述两份状态库 `retention-*.json`
