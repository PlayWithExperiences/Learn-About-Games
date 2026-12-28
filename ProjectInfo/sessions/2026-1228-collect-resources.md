# 2026-12-28 收集端：20 次 claim 得 12 份 ready、8 条 failed；一条交付补推成功，末三条来源导入无对话框

决策：無涘（既有长期授权）｜记录：DSH（scheduled collect-resources-about-game）

| 项目 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单 07:11 更新），候选 2454，当日 claim 0，剩余 20；保存原始 `preflight.json` 后按固定顺序处理 |
| 图文 | 20/20 claim；ledger **ready 12、failed 8、skipped 0、remaining 0**；串行、失败不自动重试 |
| 来源 | 17 条到达导入并全部为新导入，`import-source.reused=true` 为 0；精确标题守卫未中止任何条目；最后 3 条在 claim 后因来源导入无对话框失败，未新增来源 |
| 独立核对 | **12/12 通过**：远端 ready JSON 逐字节一致、v2 合同、YouTube oEmbed 来源归属、图片与 PPTX 完整性；思维导图深度全部为 3、折叠节点 0；12 份 PPTX 均有中文 OCR；Google Drive MD5/大小均匹配 |
| 视频 | `no_candidate`（0 ready / 0 failed）：计划仅 Venba 且已有 ready 视频记录；只读探针通过，next/batch 均无候选，未领取、未生成、未耗视频额度 |
| 清理 | `prune-delivered-notebooklm.py --apply` 成功：**84 份移除（60 artifact + 24 converted-source-png）/ 654,413,824 allocated bytes / `issues=[]`**；回执 `retention-20261228T162517297360.json` |
| 停批 | 20 次 claim 已用尽；末三条连续在 `import-source` 无对话框失败，触发连败保护并结束批次，已无剩余 claim |

## 现在可用的 12 份内容

以下均已通过独立来源、合同、产物与远端交付核对，当前状态为「已交付到 AI-Life-Mentor 持久化待学习队列」，**尚未写入 PKM，也不能直接在 PWE App 查看**。

1. Character Control with Neural Networks and Machine Learning
2. GDC Plays Jedi Knight II: Jedi Outcast with Raven Software
3. Creating Dr. Grordbort's Invaders for Magic Leap One
4. Evolving Emotional Storytelling in thatgamecompany's Sky
5. Tuning the Muzzle Velocity of the Plasma Rifle Bolt on Legendary Difficulty in HALO
6. Practical Procedural Generation for Everyone
7. The Art of Firewatch
8. How to Write Games for the Internet without Embarrassing Yourself
9. Art Direction: Escaping Your Comfort Zone
10. Super Producers: Build Your Leadership and Make Great Games
11. Don't make this assumption about your players (Developing 10)
12. Robocalypse Now: Using Deep Learning to Combat Cheating in Counter-Strike: Global Offensive

## 8 条失败（未自动重试）

| resource_id | 标题 | 阶段 | 可核查原因 |
| --- | --- | --- | --- |
| `youtube-nVeihUFtEkg` | Capturing Great Footage for Game Trailers | upload | 三项已生成并导出；上传阶段 `urlopen` 遇 SSL EOF，未产生 ready |
| `youtube-tSyt0alpoyg` | It's About Time: System Design for Mobile Free-to-Play | export | 思维导图卡片已生成；查看器打开后 `MINDMAP_FAIL: no mind-map viewer frame appeared; frames seen: []`，未导出全套产物 |
| `youtube-YISKcRDcDJg` | Building Games That Can Be Understood at a Glance | upload | 三项已生成并导出；GitHub Contents API 上传思维导图 WebP 时 `Put ... EOF`，未产生 ready |
| `youtube-u2jP0vTpAow` | GDC20 Flash Forward: Designing Serious Games for Rehabilitation in AR and VR Environments | export | 三张卡片已生成；演示文稿首选与回退路径均未完成，回退报 `DECK_FAIL: card not found` |
| `youtube-CsEarIi8RCQ` | How to Prioritize Your Dev Efforts in an Era of Rising Costs | export | 三张卡片已生成；演示文稿回退下载报 `DECK_FAIL: no completed pptx within 300s null` |
| `youtube-2VwTVIEge1g` | Splatoon and Splatoon 2: How to Invent a Stylish Franchise with Global Appeal | import-source | 浏览器例行重启后领取；`nblm-add-youtube.cjs` 报 `STEP1: no dialog` / `ADD_SOURCE_FAIL: no dialog` |
| `youtube-ZR_JBgNEeVM` | Skill-Building Series: Pixel Art and Animation in the Hi-Bit Age | import-source | 同上，来源导入对话框未出现 |
| `youtube-1-4oEp9iluE` | GDC plays Knights And Bikes with Rex Crowle | import-source | 同上；连续第 3 条 import-source 失败触发既有连败保护 |

八条均由 producer 原子记 failed，并保留 `generation_run_id`、失败报告与已导出的失败项文件；**未重试，需本人明确授权后方可逐条 retry**。

## 运行级事件

- **第 14 条交付瞬时失败，仅补推成功**：`youtube-_jsHtHZ0PcA` 发布 ready 后，单文件交付 push 报 `LibreSSL SSL_ERROR_SYSCALL in connection to github.com:443`；ledger 保持 ready，supervisor 将其标为 `ready-undelivered`。14:35 仅重跑 `publish-notebooklm-resource.sh --resource-file`，rc=0，远端 `origin/main` 回读确认；**未重新调用 NotebookLM**。supervisor 的 ready 计数为 11，最终 ledger 与实际交付均为 12。
- **浏览器例行重启**：处理满 6、12、18 条时分别重开隔离 headed Chrome；三次均在第 1 次面板检查恢复可读（`studio panel readable (attempt=1)`），未出现 Studio 空列表停批。收尾页面仍已登录，来源面板可读。
- **末三条来源导入无对话框**：16:13 处理后重开浏览器，16:17 面板可读后领取第 18 条；第 18–20 条均很快在 `nblm-add-youtube.cjs` 报 `STEP1: no dialog`。此前第 1–17 条的来源导入均正常；未轮换 Notebook、未改共享管线。
- **导出回退**：进入导出的 16 条全部在演示文稿首选页面抓取失败后回退查看器下载；其中 14 条导出成功，2 条（第 13、16 条）在回退下载失败。第 2 条在思维导图查看器阶段失败，未进入演示文稿导出。
- **来源身份守卫**：本轮继续使用仅存于本轮 runs 目录的 `run-item-guarded.py`，检查新导入来源不得复用且导入/隔离标题与目录标题精确一致；17 条到达导入的候选全部为新导入、标题匹配，守卫未中止任何条目。共享管线未修改。

## 来源与产物

- 起始浏览器就绪：已登录、来源面板可编辑、10 个 Studio 创建控件、1582 张卡；演示文稿闸门与对话通道均可用。收尾页面：已登录、1633 张 Studio 卡、来源面板可见复选框 484→501（17 条新导入、无复用）。
- 12 条 ready 的来源归属核对：YouTube oEmbed 标题、导入/隔离日志、目录标题三项均匹配；12 条均为详情阶段新导入或 URL 占位后正确解析。
- 信息图均为 2720×1530 横向 WebP；思维导图宽 2664，图高 4131–8533，展开深度全部为 3、折叠节点 0，内容节点 41–66；演示文稿 11–14 页，中文 OCR 识别字数 1726–2843，均通过。
- 独立核对首次匿名 GitHub API 遇 403 限流与 SSL EOF；改用已认证 `gh api` 经既有本机代理重查图片原始字节，首轮补回 22 张、再次重查补回余下 2 张，最终 `ready-verification.json` 为 `all_ok=true`、`problems=[]`。交付、合同、来源、Google Drive 与 12 份 PPTX/OCR 均未因网络重查而放宽标准。
- 证据：`ready-verification.json`、`verify-ready.out`、`verify-retry-gh.out`、`verify-retry-gh2.out`、`ocr-evidence/`（清理后审计记录保留）。

## 视频阶段（可选私人学习）

- 基础批次结束后读取 `learning/plan.json`：`media_policy.video.enabled=true`；计划仅 1 条材料 Venba（`source:https://www.youtube.com/watch?v=2RPdqg5fiz8`），已有 ready 视频记录。
- 只读探针：已登录、`ULTRA`、页面可读，可见且可用的「视频概览」控件 1 个；`learning-video.mjs next` 返回 `no_candidate`；`node automation/run-learning-video-batch.mjs --max 20` 退出 0，日志 `[no-candidate]` 与 `[done] ... "stop_reason":"no_candidate"`。
- 待下载暂存目录 0 项；未领取、未生成、未耗视频额度，未发生配额阻断。证据：`video-studio-probe.out`、`video-next.json`、`video.log`、`video-stage.json`。

## 清理与边界

- 清理前已写完并增强 `batch-report.json`；随后执行 `prune-delivered-notebooklm.py --batch-dir <本轮 runs 目录> --apply`，rc=0，移除 **84 份 / 654,413,824 allocated bytes**，`issues=[]`，回执 `retention-20261228T162517297360.json`（`prune-result.json` 记录摘要）。失败项、未交付产物、报告、账本、审计 JSON 与浏览器资料保留。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布收集内容到公开网站；`ready` 仅为持久化队列运输态。未修改共享收集管线、未创建新排程、未新增付费服务。
- 收尾后关闭隔离 headed Chrome，无残留采集进程。

## 待本人决定

1. 本轮 8 条 failed 是否授权逐条 `retry`（需保留旧失败、重新计入 claim）：2 条上传网络错误、3 条演示文稿导出失败、1 条思维导图查看器帧未出现、3 条来源导入无对话框。
2. 工作本收尾 1633 张 Studio 卡（起始 1582、+51）是否轮换或拆分；本轮未轮换。
3. 是否授权排查共享管线：来源导入在重启后无对话框、演示文稿页面抓取持续回退且偶发失败、GitHub 上传/读回 SSH/SSL EOF，以及既有来源标题模糊匹配误复用风险（本轮精确守卫仍仅在 runs 目录包装器，未改共享代码）。

## 证据

- 批次报告：`~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261228T0740-scheduled/batch-report.json`
- 同目录：`preflight.json`、`browser-readiness.json`、`supervisor.log`、`supervisor-state.json`、`final-outcome.json`、`items.ndjson`、`items/`、`run-item-guarded.py`、`delivery-retry-item14.out`
- 独立核对：`ready-verification.json`、`verify-ready.out`、`verify-ready.err`、`verify-retry-gh.out`、`verify-retry-gh2.out`、`ocr-evidence/`
- 视频：`video-studio-probe.out`、`video-next.json`、`video.log`、`video.err`、`video-rc.json`、`video-stage.json`
- 清理：`prune.out`、`prune.err`、`prune-result.json`、`retention-20261228T162517297360.json`
