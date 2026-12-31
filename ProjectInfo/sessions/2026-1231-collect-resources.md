# 2026-12-31 收集端：20 次 claim 跑满，18 ready / 2 failed；来源与产物核对 18/18

决策：無涘（既有长期授权）｜记录：DSH（scheduled collect-resources-about-game）

| 项目 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单 2026-12-30 18:31 生成），候选 2454，当日 claim 0，剩余 20 |
| 工作本 | 复用 f2f44865「Learn About Games 工作本 2026-12」；开始 19 个可见来源、51 张卡，结束 39 个可见来源；未轮换 |
| 图文 | 20/20 claim 用尽；ledger **ready 18、failed 2、skipped 0、remaining 0**；串行、失败不自动重试 |
| 独立核对 | **18/18 通过**：远端 ready JSON 逐字节一致、v2 合同、YouTube oEmbed 来源归属、图片与 PPTX 完整性；思维导图深度 3×17、4×1，折叠 0，内容节点 33–61；18 份 PPTX 6–15 页且中文 OCR 均过（916–3878 字）；信息图均 2720×1530，导图宽 2664；Google Drive MD5/大小均匹配 |
| 视频 | `no_candidate`（0 ready / 0 failed）：计划仅 Venba 且已有 ready 视频记录；探针通过，next/batch 均无候选 |
| 清理 | `prune-delivered-notebooklm.py --apply`：**126 份移除（90 artifact + 36 converted-source-png）/ 985,247,744 allocated bytes / `issues=[]`**；回执 `retention-20261231T174319329862.json` |
| 停批 | 20 次 claim 已用尽 |

## 现在可用的 18 份内容

以下均已通过独立来源、合同、产物与远端交付核对，当前状态为「已交付到 AI-Life-Mentor 持久化待学习队列」，**尚未写入 PKM，也不能直接在 PWE App 查看**。

1. Freeform Animation Rigging: Evolving the Animation Pipeline — `2026-1231-1228-production-iteration.json`
2. Reading the Rules of Baba Is You — `2026-1231-1243-systems-mechanics.json`
3. Designing a Trance: Meditation and Game Design — `2026-1231-1259-design-fundamentals.json`
4. Vehicle Feel Masterclass: Balancing Arcade Accessibility with Simulation Depth — `2026-1231-1313-game-feel-feedback.json`
5. GDC Plays Creature in the Well with Adam Volker — `2026-1231-1329-practitioner-interviews-podcasts.json`
6. Creating Interactive Film Scripts for 3D Adventures with Ink — `2026-1231-1345-narrative-expression.json`
7. The Distributed Art Direction of Edith Finch — `2026-1231-1401-collaboration-teams.json`
8. Lessons Learned from VR Prototyping — `2026-1231-1417-prototyping-experimentation.json`
9. Playing with Magic: Interactive Worlds and Walt Disney Imagineering — `2026-1231-1435-level-spatial-design.json`
10. GDC19 Flash Forward: Keeping Your Free-to-Play Game Fresh Through Live Operations — `2026-1231-1448-balance-economy.json`
11. Game Discoverability Day: Paid Acquisition for Smartphone Games: A Scrappy, Practical Guide — `2026-1231-1515-career-industry-practice.json`
12. The Gamer's Brain, Part 2: UX of Onboarding and Player Engagement — `2026-1231-1531-research-player-experience.json`
13. A Crash Course in Business and Leadership for Indie Game CEO's and GM's — `2026-1231-1549-leadership-creative-direction.json`
14. What did people think of my game demo? (Developing 5) — `2026-1231-1609-playtesting.json`
15. Until You Fall: Building Satisfying VR Combat on a Budget — `2026-1231-1627-production-iteration.json`
16. 4K Checkerboard in Battlefield 1 and Mass Effect Andromeda — `2026-1231-1645-systems-mechanics.json`
17. Raising the Bar: 2016's Accessibility Advancements — `2026-1231-1703-design-fundamentals.json`
18. Inertialization: High-Performance Animation Transitions in Gears of War — `2026-1231-1719-game-feel-feedback.json`

## 2 条失败（未自动重试）

| resource_id | 标题 | 阶段 | 可核查原因 |
| --- | --- | --- | --- |
| `youtube-0GROVGdetG4` | The CVAA and Gaming: Your Legal Responsibilities | export | 导图查看器首点 `OPEN: opened` 但无查看器帧，再点返回 `card not found`，`MINDMAP_FAIL: no mind-map viewer frame appeared; frames seen: []`；未产生 ready |
| `youtube-j-5BaEoSU8Y` | Slay the Spire: Success through Marketability | upload | 三项产物已导出（信息图 5,660,120 B、导图 1,277,458 B、演示文稿 13,714,123 B）；上传导图 WebP 时 GitHub Contents API 返回 `Put ... EOF`，未产生 ready |

两条均由 producer 原子记 `failed` 并保留 `generation_run_id`；**未重试，需本人明确授权后方可逐条 retry**。

## 运行级事件与核对

- **交付补推**：第 14 条 `youtube-YHbZJeeZ1aw` 发布 ready 后，单文件交付 push 报 `LibreSSL SSL_ERROR_SYSCALL in connection to github.com:443`，ledger 保持 ready；15:52:14 仅重跑 `publish-notebooklm-resource.sh --resource-file`，rc=0，远端回读确认，未重调 NotebookLM。
- **浏览器例行重启**：处理满 6、12、18 条时由 supervisor 重开隔离 headed Chrome，三次均在第 1 次面板检查恢复。
- **来源身份守卫**：本轮使用 runs 目录内 `run-item-guarded.py` 包装器；未触发中止（`guard-aborts.ndjson` 未生成）。20 条到达导入的候选全部新导入（`import-source.reused=false` 20/20），其中 5 条先以候选视频 URL 占位并在隔离前正确解析为目录标题；未发现来源误配。
- **演示文稿导出回退**：19 条进入演示文稿导出的候选，首选页面抓取均回退查看器下载；19 条均成功导出（18 条 ready，另 1 条随后在上传阶段失败）。共享管线未改。
- **独立核对**：全量 18 条首轮 17/18 通过；`youtube-Paf6B1jleCo` 的导图下载出现 `IncompleteRead`（已读 369,986 字节，尚差 49,334 字节），有界重查改用已认证 `gh api` 经既有本机代理取回完整字节（419,320 B，WEBP），最终 `all_ok=true`、`problems=[]`、18/18 通过。
- **工作本状态**：开始 19 个可见来源 / 51 张卡，结束 39 个可见来源；未达到来源上限，未轮换工作本，未删除任何来源。

## 视频阶段（可选私人学习）

- 基础批次结束后读取 `learning/plan.json`：`media_policy.video.enabled=true`；计划仅 1 条材料 Venba（`source:https://www.youtube.com/watch?v=2RPdqg5fiz8`），已有 ready 视频记录。
- 只读探针：已登录、`ULTRA`，Studio 面板归位并重载后可见且可用的「视频概览」控件 1 个；`learning-video.mjs next` 返回 `no_candidate`；`node automation/run-learning-video-batch.mjs --max 20` 退出 0，日志 `[no-candidate]` 与 `[done] ... "stop_reason":"no_candidate"`。
- 待下载暂存目录 0 项；未领取、未生成、未耗视频额度，未发生配额阻断。证据：`video-studio-probe.out`、`video-next.json`、`video.log`、`video-stage.json`。

## 清理与边界

- 清理前已写完 `batch-report.json`；随后执行 `prune-delivered-notebooklm.py --batch-dir <本轮 runs 目录> --apply`，rc=0，移除 126 份 / 985,247,744 allocated bytes，`issues=[]`，回执 `retention-20261231T174319329862.json`（`prune-result.json` 记录摘要）。失败项、未交付产物、报告、账本、审计 JSON 保留。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布收集内容到公开网站；`ready` 仅为持久化队列运输态。未修改共享收集管线，未新增付费服务，未创建新排程。
- 收尾后关闭隔离 headed Chrome，无残留采集进程，9223 端口已关闭。

## 待本人决定

1. 本轮 2 条 failed 是否授权逐条 `retry`（保留旧失败、重新计入 claim）；其中第 11 条导图导出在首点无帧后重试时卡片未找到，第 20 条上传在导图 WebP 阶段 EOF。
2. 演示文稿首选页面抓取 19/19 回退查看器下载、偶发导图导出丢帧与 GitHub 上传 EOF 是否授权排查共享管线。
3. 更早 failed 的重试授权仍未使用，与本轮 2 条分开。

## 证据

- 批次报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261231T0740-scheduled/batch-report.json`
- 同目录：`preflight.json`、`browser-readiness.json`、`supervisor.log`、`supervisor-state.json`、`final-outcome.json`、`items.ndjson`、`items/`、`run-item-guarded.py`、`delivery-retry-14.out`
- 独立核对：`ready-verification.json`、`verify-ready.out`、`verify-ready.err`、`verify-retry-gh.out`、`ocr-evidence/`
- 视频：`video-studio-probe.out`、`video-next.json`、`video.log`、`video-stage.json`
- 清理：`prune.out`、`prune-result.json`、`retention-20261231T174319329862.json`
