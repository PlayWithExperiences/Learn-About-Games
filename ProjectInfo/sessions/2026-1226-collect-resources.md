# 2026-12-26 收集端：17 次 claim 得图文 12+5；来源误配在发布前拦下，Studio 空列表停批余 3 条

决策：無涘（既有长期授权）｜记录：DSH（scheduled collect-resources-about-game）

| 项目 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单启用），候选 2454，当日 claim 0，剩余 20 |
| 图文 | 17/20 claim；ledger **ready 12、failed 5**；剩余 3 条未领取；按预检顺序串行、失败不自动重试 |
| 来源 | 12 条 ready 均为新导入，`import-source.reused=true` 为 0；9 条先以候选视频 URL 占位导入并正确解析；未发现其他已交付条目的来源误配 |
| 独立核对 | **12/12 通过**：远端 ready JSON 逐字节一致、v2 合同、YouTube oEmbed 来源归属、WebP/PPTX 完整性；思维导图深度 3×9、4×3，折叠 0；12 份 PPTX 均有中文 OCR（中文识别字数 1,570–2,611） |
| 视频 | `no_candidate`（0 ready / 0 failed）：计划仅 Venba 且已有 ready 视频记录；未领取、未生成、未耗视频额度 |
| 清理 | `prune-delivered-notebooklm.py --apply` 成功：**84 份移除（60 artifact + 24 converted-source-png）/ 641,257,472 allocated bytes / `issues=[]`**；回执 `retention-20261226T160144897982.json` |
| 停批 | 第 18 条在 claim 前遇 Studio 制品列表 0 卡（运行级通道故障，未耗 claim）；两次有限重开 headed Chrome 及冷却后强制 reload 仍未恢复，停止。当日额度尚余 3 次 |

## 现在可用的 12 份内容

以下均通过独立来源、合同、产物与远端交付核对，当前状态为「已交付到 AI-Life-Mentor 持久化待学习队列」，**尚未写入 PKM，也不能直接在 PWE App 查看**。

1. GDC Summer Dev Speedrun - Yooka Laylee And The Impossible Lair With Chris Sutherland
2. Jumpstarting Your Creativity: From Hobbyist to Professional
3. Simple and Powerful Animation Compression
4. Trial by Fire: The Making of Little Inferno
5. Monetization Design: The Dark Side of Gacha
6. Skill-Building Series: Making The Designer-Writer Collaboration Work
7. Geometry in Milliseconds: Real-Time Constructive Solid Geometry
8. Community Marketing and Management at Your Best and Worst Times
9. Concrete Practices to Be a Better Leader: Framing & Intention
10. Matchmaking for Engagement: Lessons from Halo 5
11. Nioh: Talking with Samurai
12. Extreme SIMD: Optimized Collision Detection in Titanfall

## 5 条失败（未自动重试）

| resource_id | 标题 | 阶段 | 可核查原因 |
| --- | --- | --- | --- |
| `youtube-B78nGssBCHo` | Bringing Mars Down to Earth: Designing Educational Games for Low Income Students | upload | 三项产物已导出；上传前查询 GitHub 图床 `Medill-East/LAG-Images-01` 报 `api.github.com` EOF，未产生 ready |
| `youtube-hwVD8aFrgFY` | GDC Plays indivisible with Mike Z and Mariel Cartwright | upload | 三项产物已导出；上传阶段 `<urlopen error EOF occurred in violation of protocol (_ssl.c:1129)>`，未产生 ready |
| `youtube-Md8l_GK9Sfg` | A Living Painting: The Rendering and Art of 11-11 Memories Retold | export | 演示文稿首选路径失败后回退查看器下载，报 `DECK_FAIL: card not found`；导图已核验，未产生 ready |
| `youtube-V3PiM1y3jRI` | Ethics in the Game Industry | isolate-source | **来源误配在发布前拦下**：`pre-claim-source-lookup` 显示 present，`import-source.reused=true` 的标题为 `Motherhood in the Game Industry`，`isolate-source.kept` 仍为这个错误来源；YouTube oEmbed 确认候选视频标题是 `Ethics in the Game Industry`。在导出/发布前终止该项 runner，producer `fail` 记录 isolate-source；没有 ready JSON、没有交付误配产物 |
| `youtube-M0uuDsjy4b0` | Taming the Chaos: Lessons in Project Management | upload | 三项产物已导出；上传阶段 `<urlopen error EOF occurred in violation of protocol (_ssl.c:1129)>`，未产生 ready |

五条均由 producer 原子记 failed，并保留 `generation_run_id`、失败报告与已导出的失败项文件；**未重试，需本人明确授权后方可逐条 retry**。

## 运行级事件

- **来源误配与发布前拦截（第 12 条）**：`youtube-V3PiM1y3jRI` 的候选标题为 `Ethics in the Game Industry`，但 notebook 中存在的相近旧来源被 `reused=true` 复用；已生成的摘要与三项卡片均围绕 `Motherhood in the Game Industry`。13:10:52 在导出阶段、任何 publish 之前终止该 runner 与其子进程；13:11:18 用 producer `fail` 记 `isolate-source`，并写入 `manual-abort-item12.json`。后续 8 个候选改走仅存于本轮 runs 目录的 `run-item-guarded.py` 包装器：遇到 `import-source.reused=true` 或导入/隔离标题与目录精确标题不一致，即在发布前终止并调用 producer `fail`。**共享管线未改**；其余 7 条经输出检查为新导入、标题一致，产物已交付。此根因与 12-20、12-23 的复用误配同类，说明 `source_identity_ok`/`title_matches` 仍会把相近标题当作同一来源，待本人授权修管线。
- **第 2 条交付瞬时失败已仅重跑交付**：`youtube-Zzxf9pWpWx4` 于 08:32 发布 ready 后推送单文件交付提交报 `LibreSSL SSL_ERROR_SYSCALL`，ledger 保持 ready；08:34 只重跑 `publish-notebooklm-resource.sh --resource-file`，rc=0，远端回读确认；未重调 NotebookLM。
- **Studio 空列表停批（第 18 条，未耗 claim）**：`youtube-t8vplu0JXR4` 在 claim 前读 Studio 返回 `panel=true / createButtons=10 / count=0`，runner 以 rc=3 `ITEM_BLOCKED_STUDIO` 结束。随后两次有限重开 headed Chrome（每次 3 次面板检查，均等待 90 秒以上）仍未恢复；退出后额外冷却并强制 reload，仍为 0 卡；DOM 显示 `artifact-library-container-empty` 与 shimmer。页面此时仍已登录，来源面板可读（复选框 466，收尾来源 464）。按运行级浏览器/Studio 不可用停批，未领取第 18–20 条：`youtube-t8vplu0JXR4`、`youtube-Xl_mWNFpqec`、`youtube-GaK69kwk3m4`。未轮换 Notebook。
- **第 10 条自愈**：`youtube-Iqmg4gblreo` 生成阶段 Studio 列表一度返回空，连续刷新 6 次后卡出现，最终正常交付。
- **第 6 条后例行重启**：10:19 处理满 6 条后重开隔离浏览器，面板恢复（1 次检查），成功继续后续条目。
- **交付校验补网**：首次独立核对 12/12 的交付、合同、来源与 PPTX OCR 通过，4 张信息图从 GitHub contents API 下载时正文截断；有界重查用已认证 `gh api` 取回完整字节并比对 blob/Pillow，最终 `all_ok=true`、`problems=[]`。证据保留了首次失败和重查输出。

## 来源与产物

- 12 条 ready 的来源归属核对：oEmbed 标题、导入/隔离日志、摘要/边界中出现目录标题三项均匹配；`import-source.reused=false` 12/12；URL 占位 9 条。
- 信息图均为 2720×1530 横向 WebP；思维导图宽 2664，图高 4287–13683，展开深度 3×9、4×3，折叠节点 0，内容节点 39–121；演示文稿 11–14 页，OCR 中文识别字数 1,570–2,611。
- 独立核对输出：`ready-verification.json`、`verify-ready.out`、`verify-retry-gh.out`、`ocr-evidence/`。清理后这些本地副本按技能规则已删除或保留；审计记录未删。

## 视频阶段（可选私人学习）

- 基础批次结束后读取 `learning/plan.json`：`media_policy.video.enabled=true`；计划仅 1 条材料 `source:https://www.youtube.com/watch?v=2RPdqg5fiz8`（Venba），已有 ready 视频记录 `venba-video-20261110.json`。
- 只读探针：页面已登录、`ULTRA`、长期本可读，页面可见且启用的「视频概览」控件 1 个；此时 Studio 制品列表为 0 卡（见上，仅说明 Studio 列表状态）。
- `learning-video.mjs next` 返回 `{"ok":true,"status":"no_candidate","candidate":null}`；`node automation/run-learning-video-batch.mjs --max 20` 退出 0，日志 `[no-candidate]` / `[done] ... "stop_reason":"no_candidate"`。待下载暂存目录 0 项；未领取、未生成、未耗视频额度，未发生配额阻断。

## 清理与边界

- 清理前已写完并增强 `batch-report.json`；随后执行 `prune-delivered-notebooklm.py --batch-dir <本轮 runs 目录> --apply`，rc=0，移除 **84 份 / 641,257,472 allocated bytes**，`issues=[]`，回执 `retention-20261226T160144897982.json`（`prune-result.json` 记录摘要）。失败项、未交付产物、报告、账本、审计 JSON 与浏览器资料保留。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布收集内容到公开网站；`ready` 仅为持久化队列运输态。未修改共享收集管线、未创建新排程、未新增付费服务。
- 收尾后关闭隔离 headed Chrome，无残留采集进程。

## 待本人决定

1. 本轮 5 条 failed 是否授权逐条 `retry`（需保留旧失败、重新计入 claim），包括 3 条上传 EOF、1 条 deck 回退 `card not found` 与 1 条来源误配（重试前需先解决来源隔离误复用）。
2. 第 18–20 条未领取：是否待 Studio 列表恢复后补跑？当前两次重开加一次冷却后 reload 仍为空，是否需排查工作本规模（约 1500+ 卡 / 464 来源）与轮换/拆分方案。
3. 是否授权修复共享管线的来源身份误配：`source_identity_ok`/`title_matches` 对相近标题（如 Ethics/Motherhood in the Game Industry）判定同一来源，造成本轮第 12 条在 claim 后生成错误材料（已在发布前拦下）；以及是否排查 deck 首选导出持续回退、上传 SSL EOF、Studio 列表空/不可读问题。

## 证据

- 批次报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261226T0740-scheduled/batch-report.json`
- 同目录：`preflight.json`、`browser-readiness.json`、`supervisor.log`、`supervisor-state.json`、`final-outcome.json`、`items.ndjson`、`items/`、`manual-abort-item12.json`、`run-item-guarded.py`、`supervisor-resume.sh`、`recovery-*`、`diag-studio-dom.out`
- 独立核对：`ready-verification.json`、`verify-ready.out`、`verify-retry-gh.out`、`ocr-evidence/`
- 视频：`video-stage.json`、`video-next.json`、`video.log`、`video.err`、`video-rc.json`、`video-studio-probe.out`
- 清理：`prune.out`、`prune.err`、`prune-result.json`、`retention-20261226T160144897982.json`
