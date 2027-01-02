# 2027-01-02 收集端：20 次 claim 跑满，19 ready / 1 failed；来源与产物核对 19/19

决策：無涘（既有长期授权）｜记录：DSH（scheduled collect-resources-about-game）

| 项目 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单 2027-01-02 07:11 生成），候选 2454，当日 claim 0，剩余 20 |
| 工作本 | 复用 f2f44865「Learn About Games 工作本 2026-12」；开始 39 个可见来源、111 张卡，结束 58 个可见来源、168 张卡；未轮换 |
| 图文 | 20/20 claim 用尽；ledger **ready 19、failed 1、skipped 0、remaining 0**；串行、失败不自动重试 |
| 独立核对 | **19/19 通过**：远端 ready JSON 逐字节一致、v2 合同、YouTube oEmbed 来源归属、图片与 PPTX 完整性；思维导图深度 3×14、4×5，折叠 0，内容节点 27–88；19 份 PPTX 5–15 页且中文 OCR 均过（645–3,674 字）；信息图均 2720×1530，导图宽 2664；Google Drive MD5/大小均匹配 |
| 视频 | `no_candidate`（0 ready / 0 failed）：计划仅 Venba 且已有 ready 视频记录；探针通过，next/batch 均无候选 |
| 清理 | `prune-delivered-notebooklm.py --apply`：**133 份移除（95 artifact + 38 converted-source-png）/ 1,025,593,344 allocated bytes / `issues=[]`**；回执 `retention-20270102T131419199101.json` |
| 停批 | 20 次 claim 已用尽 |

## 现在可用的 19 份内容

以下均已通过独立来源、合同、产物与远端交付核对，当前状态为「已交付到 AI-Life-Mentor 持久化待学习队列」，**尚未写入 PKM，也不能直接在 PWE App 查看**。

1. NPC Voice Design in The Division 2 — `2027-0102-0801-production-iteration.json`
2. Forgiveness Mechanics: Reading Minds for Responsive Gameplay — `2027-0102-0818-systems-mechanics.json`
3. Visual Language of Electronauts: An Immersive Sound Based VR Experience — `2027-0102-0839-game-feel-feedback.json`
4. GDC Plays Elsinore with Eric Butler and Connor Fallon — `2027-0102-0854-practitioner-interviews-podcasts.json`
5. Narrative Sorcery: Coherent Storytelling in an Open World — `2027-0102-0912-narrative-expression.json`
6. Intrinsically Motivated Teams: Applying Self-Determination Theory — `2027-0102-0928-collaboration-teams.json`
7. Building a Living World from Ancient Ruins in Assassin's Creed Odyssey — `2027-0102-0944-level-spatial-design.json`
8. MUD: Messrs Bartle and Trubshaw's Astonishing Contrivance — `2027-0102-1001-criticism-values-history.json`
9. The Reality of Making Hololens Games — `2027-0102-1018-prototyping-experimentation.json`
10. Killer Portfolio or Portfolio Killer 2019: Advice from Industry Artists — `2027-0102-1036-career-industry-practice.json`
11. GDC19 Flash Forward: Macroeconomics of a Game Economy — `2027-0102-1049-balance-economy.json`
12. A Deep Dive into the 12 Motivations: Findings from 400,000+ Gamers — `2027-0102-1107-research-player-experience.json`
13. Play Your Way to Higher Pay: What Leaders Can Learn from Game Designers — `2027-0102-1124-leadership-creative-direction.json`
14. Elementary School Play Testers [Team Management] — `2027-0102-1139-playtesting.json`
15. Start-And-Discard: A Unified Workflow for Development and Live — `2027-0102-1156-production-iteration.json`
16. Going Off-Script: Refactoring the NPC Mission System in Assassin's Creed: Origins — `2027-0102-1212-systems-mechanics.json`
17. Dots That Go for Walks: How to Maximize Minimal UI — `2027-0102-1229-design-fundamentals.json`
18. Mastering Kombat: Designing Mortal Kombat 11's Empowering Tutorial Mode — `2027-0102-1246-game-feel-feedback.json`
19. GDC plays Nowhere Prophet with Martin Nerurkar — `2027-0102-1304-practitioner-interviews-podcasts.json`

## 1 条失败（未自动重试）

| resource_id | 标题 | 阶段 | 可核查原因 |
| --- | --- | --- | --- |
| `youtube-htUPKDA50ts` | Design Epiphanies from Qwirkle and Other Games | isolate-source | 导入后来源标题仍为 URL 占位 `https://www.youtube.com/watch?v=htUPKDA50ts`（`reused=false`、`title_is_url_placeholder=true`）；隔离脚本按别名标题匹配到 0 个来源（total 40；near matches: []），报 `ISOLATE_FAIL`；未产生 ready |

该条由 producer 原子记 `failed` 并保留 `generation_run_id`；**未重试，需本人明确授权后方可逐条 retry**。

## 运行级事件与核对

- 浏览器例行重启：处理满 6、12、18 条时由 supervisor 重开隔离 headed Chrome，三次均在第 1 次面板检查恢复；本轮无 claim 前阻塞，无交付失败。
- 来源身份守卫：本轮使用 runs 目录内 `run-item-guarded.py` 包装器；未触发中止（`guard-aborts.ndjson` 未生成）。19 条 ready 的 `import-source.reused=false` 19/19；3 条先以候选视频 URL 占位（`htUPKDA50ts`、`tzF8B6DWlfk`、`aACUZ769djE`），后两条在隔离前正确解析为目录标题，`htUPKDA50ts` 未解析即失败；未发现来源误配。
- 演示文稿导出回退：19 条进入演示文稿导出的候选，首选页面抓取均回退查看器下载，19 条均成功导出并交付。共享管线未改。
- 独立核对：首轮 `verify_ready.py` 的交付、合同、来源与 PPTX/OCR 均通过，但 38 项图片下载全部因本机网络失败（代理 `Connection refused` / 连接重置 / 无路由）；有界重查改用已认证 `gh api` 经既有本机代理取回 38/38 图片字节，最终 `all_ok=true`、`problems=[]`、19/19 通过（`verify-retry-gh.out`）。
- 工作本状态：开始 39 个可见来源 / 111 张卡，结束 58 个可见来源 / 168 张卡；未达到来源上限，未轮换工作本，未删除任何来源。

## 视频阶段（可选私人学习）

- 基础批次结束后读取 `learning/plan.json`：`media_policy.video.enabled=true`；计划仅 1 条材料 Venba（`source:https://www.youtube.com/watch?v=2RPdqg5fiz8`），已有 ready 视频记录。
- 只读探针：已登录、`ULTRA`，Studio 面板归位并重载后可见且可用的「视频概览」控件 1 个；`learning-video.mjs next` 返回 `no_candidate`；`node automation/run-learning-video-batch.mjs --max 20` 退出 0，日志 `[no-candidate]` 与 `[done] ... "stop_reason":"no_candidate"`。
- 待下载暂存目录 0 项；未领取、未生成、未耗视频额度，未发生配额阻断。证据：`video-studio-probe.out`、`video-next.json`、`video.log`、`video-stage.json`。

## 清理与边界

- 清理前已写完 `batch-report.json`；随后执行 `prune-delivered-notebooklm.py --apply`，rc=0，移除 133 份 / 1,025,593,344 allocated bytes，`issues=[]`，回执 `retention-20270102T131419199101.json`（`prune-result.json` 记录摘要）。失败项、未交付产物、报告、账本、审计 JSON 与浏览器资料保留。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布收集内容到公开网站；`ready` 仅为持久化队列运输态。未修改共享收集管线，未新增付费服务，未创建新排程。
- 收尾后关闭隔离 headed Chrome，无残留采集进程，9223 端口已关闭。

## 待本人决定

1. 本轮 1 条 failed 是否授权逐条 `retry`（保留旧失败、重新计入 claim），即第 3 条 URL 占位来源未及解析导致隔离失败。
2. 演示文稿首选页面抓取 19/19 回退查看器下载、本轮首轮图片下载网络失败是否授权排查共享管线。
3. 更早 failed 的重试授权仍未使用，与本轮 1 条分开。

## 证据

- 批次报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20270102T0740-scheduled/batch-report.json`
- 同目录：`preflight.json`、`browser-readiness.json`、`supervisor.log`、`supervisor-state.json`、`final-outcome.json`、`items.ndjson`、`items/`、`run-item-guarded.py`、`verify-ready.out`、`verify-retry-gh.out`
- 视频：`video-studio-probe.out`、`video-next.json`、`video.log`、`video-stage.json`
- 清理：`prune.out`、`prune-result.json`、`retention-20270102T131419199101.json`
