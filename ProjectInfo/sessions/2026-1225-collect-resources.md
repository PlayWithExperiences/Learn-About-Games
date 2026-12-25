# 2026-12-25 收集端：20 次 claim 用尽，图文 16 ready / 4 failed；Option 1 首次实跑成功、视频阶段无候选

决策：無涘（既有长期授权）｜记录：DSH（scheduled collect-resources-about-game）

| 项目 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单启用），候选 2454，当日 claim 0，剩余 20 |
| 图文 | 20/20 claim；ledger **ready 16、failed 4**；全部按照技能逐条串行、不自动重试 |
| 来源 | 20 条已 claim 项均为新导入，`import-source.reused=true` 为 0；12 条以视频 URL 占位导入，随后均正确解析；来源 428→448 |
| 独立核对 | **16/16 通过**：远端 ready JSON 字节一致、v2 合同、YouTube oEmbed 来源归属、WebP/PPTX 完整性；思维导图深度 3×15、4×1，折叠 0；16 份 PPTX 均有中文 OCR |
| 视频 | `no_candidate`（0 ready / 0 failed）：计划仅 1 条材料（Venba）且已有 ready 视频记录；未领取、未生成、未耗视频额度 |
| 清理 | `prune-delivered-notebooklm.py --apply` 成功：**112 份移除 / 906,379,264 allocated bytes / `issues=[]`**；回执 `retention-20261225T195104049194.json` |

16 份 ready 均已逐字节交付到 AI-Life-Mentor `origin/main` 的 `notebooklm-resources`，是待消费运输态，**尚未写入 PKM，也不能直接在 PWE App 查看**。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。

## 现在可用的 16 份内容

以下均通过来源、合同、产物与远端交付核对，当前状态为「已交付到待学习队列」：

1. Build Great Tools: Workflow Guidelines from Vicarious Visions
2. Noise-Based RNG
3. How I Got My Mom to Play Through Plants vs. Zombies
4. Fighting Legos: Audio Choreography for Battle Design
5. Game Discoverability Day: Free vs. Paid: Discoverability for Smaller Mobile Games
6. GDC Plays Afterparty with game director Adam Hines
7. R-E-S-P-E-C-T: Practical Tips to Prevent Abuse & Build Team Trust
8. Interactive Story Without Challenge Mechanics: The Design of Firewatch
9. VR Lessons Learned in the Level Design of 'Blood & Truth'
10. What to Write So People Buy: Selling Your Game Without Feeling Sleazy
11. You Can Take an Arrow to the Knee and Still Be an Adventurer
12. No Man's Sky: Grit
13. Empathizing with Steam: How People Shop for Your Game
14. Playtesting: Avoiding Evil Data
15. Game Art Remastered: From Crash, to Kerrigan, to Corley Motors
16. Boss Up: Boss Battle Design Fundamentals and Retrospective

## 4 条失败（未自动重试）

| resource_id | 标题 | 阶段 | 可核查原因 |
| --- | --- | --- | --- |
| `youtube-bfw5B7wZjrE` | Defense Against the Dark Arts: Budgets and Budget Reporting | export | 演示文稿首选路径失败后回退查看器下载，报 `DECK_FAIL: card not found` |
| `youtube-lZE7Vv2Opuw` | Designing Social Play for Sky: Children of the Light | export | 同上：两条演示文稿导出路径都报 `card not found` |
| `youtube-FEK8Ggg2xxQ` | Data Driven Granular Synthesis for Video Games | upload | 上传前查询图床分卷 `Medill-East/LAG-Images-01` 时 `api.github.com` 返回 EOF；三项产物已导出，但未写 ready |
| `youtube-kODJsQGXanU` | Destructible Environments in Control: Lessons in Procedural Destruction | export | 思维导图导出报 `MINDMAP_FAIL: no mind-map viewer frame appeared; frames seen: []` |

四条均由 producer `fail` 原子记录，已保留失败尝试与 `generation_run_id`；**未重试，需本人明确授权后方可逐条 `retry`**。

## 运行级事件

- **演示文稿页面网络栈导出路径本轮全部回退**：首选 `nblm-capture-deck.cjs` 对所有进入导出的条目失败，回退到查看器「更多 → 下载」后，16 条成功取得并经 ZIP/PPTX、MD5 与中文 OCR 校验；另外 2 条在回退路径报 `card not found`（上表）。这是技能允许的备用路径，但首选路径稳定性仍待观察。
- **一次交付瞬时失败已仅重试交付步骤**：`youtube-qU2xxIzUlyA` 在 10:59 发布 ready 后，`publish-notebooklm-resource.sh` 拉取 `origin/main` 报 `LibreSSL SSL_ERROR_SYSCALL`，本地提交 `34530329` 已生成、ledger 保持 ready。稍后只重跑同一交付脚本，rc=0，临时工作树推送提交 `daf6bc70` 并远端回读确认；没有重调 NotebookLM。
- **预检第 20 位被运营顺序更新挤出**：`library-order.json` 于 18:31:12 更新。原预检第 20 位 `youtube-LnCOkQ-f8AQ` 在 claim 时被 producer 拒绝（「候选已变化或不在本轮首位」），**未消耗 claim、未写入 ledger**。随后保存新的 `preflight-continuation.json`（claimed_today=19、remaining=1，首位为 `youtube-kODJsQGXanU`），用新首位消耗最后 1 次 claim；该条在 export 失败。没有静默换材料。
- **浏览器恢复**：共 6 次重开隔离 headed Chrome（第 6/12/18 条后的例行重启，以及第 8/13/20 条 claim 前阻断后的恢复），均恢复为可读 Studio 面板。3 次 claim 前阻断（1 次 deck、2 次 studio，均 rc=3）未消耗 claim，重启浏览器后补做对应候选。
- **启动前纠错（均未消耗 claim）**：首次预检命令路径拼写误指不存在的 inbox；发现后在首次 claim 前用真实 `AI-Life-Mentor/notebooklm-resources` 重跑，候选清单 20/20 相同（旧响应留存为 `preflight-invalid-path.json`）。首个监督脚本因 macOS bash 3.2 不支持 `mapfile` 在开跑前退出，改为兼容循环后重启。两次纠错均未改 ledger、inbox 或业务状态。
- 工作本收尾为 1477 张 Studio 卡、448 条来源（开工前 1417 卡、428 来源；+60 卡、+20 来源）。浏览器已于收尾关闭，无残留采集进程。

## 预检、就绪与生产

- 07:40 `preflight --limit 20` 保存原始 `preflight.json`：`ready_to_claim`，`order=library`，候选 2454，当日初始 claimed 0、剩余 20。
- 第一次 claim 前，用隔离画像复用 headed Chrome（CDP 9223，`LAG_BROWSER_TTL_SECONDS=43200`，`LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"`）。只读探针通过：页面 `ready_state=complete`、ULTRA、无登录提示；Studio 面板 true、10 个新建控件、1417 张卡、来源 428；deck 与 chat 可用。未消耗 claim。证据：`browser-readiness.json`、`probe-studio.json`、`probe-*.out`、`page-evidence.out`。
- **Option 1 首次实际跑通**：16 条 ready 的图片经 WebP 上传到 `Medill-East/LAG-Images-01` 并回读 SHA-256/git blob，PPTX 上传至 Google Drive `Learn-About-Games-Slides` 并核验服务端 MD5/size 与公开预览。此前仅在测试探针中验证过；今日是自然轮首次全链通过。独立核对通过 GitHub raw/contents API 与 Drive 列表再次确认远端字节/MD5。
- 每条候选严格串行：预检顺序处理，逐条 claim，单来源隔离，再生成文字总结、横向手绘信息图、完整展开思维导图和中文演示文稿；未遇 429 或配额提示。每日 20 次 claim 用尽后自然停止。
- 独立核对 `ready-verification.json`：`ready_audited=16`、`all_ok=true`、`problems=[]`；16/16 远端 ready JSON 与 `origin/main` 字节一致；16/16 来源核对（oEmbed 标题、导入/隔离记录、标题出现在总结或边界）通过；16/16 三件产物核对通过。网络抖动影响的图片远端核对已通过现有代理下的 GitHub API 重查补齐。

## 视频阶段（可选私人学习）

- 基本批次结束后读取 `learning/plan.json`，`media_policy.video.enabled=true`；计划只有 1 条材料 `source:https://www.youtube.com/watch?v=2RPdqg5fiz8`（Venba），已有 `ready` 视频记录 `venba-video-20261110.json`。
- 重开同一隔离画像的 headed Chrome 做只读探针：Studio 面板 true、10 个新建控件、1477 张卡（187 张视频卡）、1 个可见且可用的「视频概览」控件，deck 与 chat 可用。未生成、未领取。
- 注册器 `learning-video.mjs next` 返回 `{"ok":true,"status":"no_candidate","candidate":null}`；`node automation/run-learning-video-batch.mjs --max 20` 退出 0，日志 `[no-candidate]`、`[done] {"ready":0,"failed":0,"stop_reason":"no_candidate"}`。待下载暂存目录为空（0 项），今日无新视频记录；未发生配额阻断。

## 清理

- 按技能先写完本轮 `batch-report.json`，再执行 `python3 automation/prune-delivered-notebooklm.py --batch-dir <本轮 runs 目录> --apply`，rc=0。
- 结果为 **112 份移除（80 artifact + 32 converted-source-png）/ 906,379,264 allocated bytes / `issues=[]`**，回执 `retention-20261225T195104049194.json`。全部为已证明可从远端取回的已交付媒体副本；失败项、未交付产物、报告、账本与浏览器资料均保留。

## 待本人决定

1. 本轮 4 条 failed 是否授权逐条 `retry`（需保留旧失败记录并重新计入当天 claim）。
2. 工作本已 1477 张 Studio 卡 / 448 条来源，是否轮换或拆分；本日读取已接近 240 秒 CDP 上限但未再出现昨日的大面积超时。
3. 是否授权排查演示文稿首选页面网络栈导出路径本轮全部回退，以及两条回退 `card not found`、一条图床 API EOF、一条导图查看器帧未出现的具体原因（共享管线本轮未改）。

## 证据

- 批次报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261225T0740-scheduled/batch-report.json`
- 同目录：`preflight.json`、`preflight-continuation.json`、`preflight-invalid-path.json`、`final-outcome.json`、`browser-readiness.json`、`supervisor.log`、`items.ndjson`、`items/`、`probe-*`、`page-evidence.out`
- 独立核对：`ready-verification.json`、`verify-ready-pre-prune.out`、`verify-retry-quick.out`、`verify-retry-quick2.out`、`verify-retry-gh.out`、`ocr-evidence/`
- 视频：`video-readiness.json`、`video-studio-probe.out`、`video-deck-probe.out`、`video-chat-probe.out`、`video-readiness-evidence.out`、`video-next.json`、`video.log`、`video.err`、`video-rc.json`
- 清理：`prune.out`、`prune.err`、`prune-result.json`、`retention-20261225T195104049194.json`
