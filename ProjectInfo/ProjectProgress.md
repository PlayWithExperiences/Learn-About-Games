## 自动化浏览器独立 App 标识隔离 · 2026-12-31 17:25 +0800 · Antigravity

根治日常 Chrome 关闭后点击 Dock 被 macOS LaunchServices 激活到 `Learn-About-Games` 自动化配置的问题。本机已安装官方 `Google Chrome Beta 161.0.8219.4`（`com.google.Chrome.beta` ≥ 既有 159 配置版本）；新增 `automation/browser/lib/browser-target.cjs`，`launch.cjs` 在 macOS 默认优先选用 `channel: 'chrome-beta'`（顺延 Canary / Dev，支持 `LAG_BROWSER_CHANNEL` / `LAG_CHROME_PATH` 覆盖，缺失才回退主 Chrome 并告警），`nblm-export-mindmap.cjs` 改用同解析器并给无头 SVG 栅格化分配用完即删的临时 `--user-data-dir`。隔离副本端到端实测 `launch.cjs` 直接复用既有 NotebookLM 登录态、读出 Studio 面板（10 按钮 / 111 卡）且 SIGTERM 干净退出；`node:test` 11/11、Vitest 3/3、`astro check` 0 errors/0 warnings 均通过，未干扰当天进行中的第 19–20 条批处理。跨模型复核因本机 Codex 目录权限 / DSH 环境变量 / Claude OAuth 均不可用，当前标待审。

## 收集端本地集成 2026-12-04T21:10:58.203467+08:00 - Codex / Director

已将已验候选接入当前本地主仓，保留今晚Owner的其它修复。26项离线场景与22项门检查通过，两项包装不重复计数。真实NotebookLM与下一既有07:40自然轮待验，未重跑或公开推送。[本地集成记录](sessions/2026-1204-learning-pipeline-integration.md)。

## 每日学习视频暂存 · 2026-12-01 02:22 +0800 · Codex

07:40 视频下载使用项目状态目录的 `video-downloads/<id>/`。登记成功后清除暂存副本，失败时保留源文件。暂存目录达到 20 个时暂停新增视频。Downloads 清理 18 份重复视频。核对记录见 [每日视频暂存](sessions/2026-1201-learning-video-staging.md)。

## 07:40 收集任务汇报 · 更新于 2026-11-14T12:39:07+08:00 · Codex

共享收集技能已加入给本人看的汇报规则。先说有哪些内容能看、在哪里看，再说还有什么没完成。末尾链接本机批次报告。

## 职业配色与Sharp维护已发布 · 2026-11-10T22:09:49.812921+08:00 · Codex

runtime53addcb经具体批准及必要AA验证修正发布，run42828249384成功：113文件0错误/0警告、262单测、171 Chromium通过/4条件跳过、161页。首页与地图CSS SHA256 e3b2c3ceca7fa1b829d3723e4c43a046c37001fd0d796a15f8b19b28ab2444f5与验收构建逐字节一致。层级底色来自PWE共享24/12/4派生值，保留标签/线型与职业映射；核心节点控件用既有正文色，24个实际控件最低5.05。Sharp/native锁图0.35.5，其余依赖另核。

初轮42824576133因聚合静态矩阵等待稳定控件时耗尽总测试预算而失败，部署跳过。保留原12组合与4.5/线型门槛、默认单用例30秒，分成12个静态场景并使用既有减少动态效果偏好，新增控件检查后复验通过。未用跳过/降阈值/force click冒充通过。局部发布不等于全站品牌验收；后续字号、图谱全页及其它资产继续，新发布另获具体授权。公开证据：ProjectInfo/evidence/2026-1110-career-sharp-publication.json。

## PWE公共界面基线已发布 · 2026-11-10T13:34:22+08:00 · 记录：Codex

已按本人具体授权发布runtime7ec4ce9，run42760306259构建/部署成功；113文件检查0错误、262单测与160 Chromium通过（4条件跳过）、161页。已核正式首页/地图同用与本地验证逐字节一致的CSS，普通文楷来源及样本字体可读。发布前两次CI分别拦住日志title缺失、职业标签对比不足；均已修复且未降低标准、未改知识数据/Logo/语义填色。公开运行回执：ProjectInfo/evidence/2026-1110-pwe-ui/publication.json。

本次基础色字已上线；分类/职业语义色与整站品牌验收仍待后续单位。后续公开改动需新的具体发布授权。下方本地候选记录为发布前历史。

## PWE公共界面基线局部候选 · 2026-11-10 · 记录：Codex / Brand Owner

现有公共UI变量与字体已在隔离分支接入PWE v0.4真源，System/Light/Dark与数据/内容/Logo保持；仅本地候选，未推送或发布。类型检查、160页构建、18组渲染与13项主题检查已通过（另1项有意跳过）。知识图分类色与职业填色仍待下一有界单位，整站品牌状态仍needs_changes；来源、截图与发布边界见`docs/devlog/2026-11-10-pwe-ui-baseline.md`。

## 既有资源任务的可选NotebookLM视频阶段 · 2026-11-10 03:35 +0800 · 记录：Codex

已将可选视频步骤接到实际07:40 DSH任务读取的共享skill，旧prompt仅引用同一参考。根据Mentor media_policy每日最多一份、串行、零自动重做；只读真实来源，下载后完整音画解码/SHA注册，失败留痕，不公开上传视频。

当前66秒中文竖屏样片已取得并在PWE学习流播完；手机缓存单元检查通过，物理原生播放仍待本人解锁。未来自然轮尚未发生，未启用已暂停的Codex自动化、不改公开站点内容。实现链与边界见`../PWE-Harness/ProjectInfo/handoffs/2026-1110-learning-flow.md`。

# ProjectProgress

## 1315 收集端：20 次 claim 跑满，19 ready / 1 failed，来源与产物核对 19/19（2027-01-02 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`（公共库选题清单 2027-01-02 07:11 生成），候选 2454，当日 claim 0。claim 20/20 用尽：**ledger ready 19、failed 1、remaining 0**；19 份全部推到 AI-Life-Mentor `origin/main` 并逐字节核对（19/19），合同、来源归属、产物核对均 19/19（信息图 2720×1530、导图宽 2664、展开深度 3×14 / 4×5 折叠 0、PPTX 5–15 页中文 OCR 全过）。
- 工作本：复用 f2f44865「Learn About Games 工作本 2026-12」（开始 39 来源/111 卡，结束 58 来源/168 卡；未轮换）；19 条 ready 全部新导入、无复用（3 条 URL 占位，后两条正确解析）。
- 失败 1 条：`youtube-htUPKDA50ts` 在 isolate-source 阶段失败——导入后来源标题仍为 URL 占位，隔离脚本按别名匹配 0 个来源（total 40）；按 producer 记 failed，未自动重试。
- **运行事件**：处理满 6、12、18 条时三次例行重开 headed Chrome 均首次恢复；无 claim 前阻塞、无交付失败；19 条进入演示文稿导出的候选全部回退查看器下载并成功导出；独立核对首轮 38 项图片下载因本机网络失败，有界重查改用已认证 `gh api` 取回 38/38，最终 `all_ok=true`、`problems=[]`。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划仅 Venba 且已有 ready 视频记录；Studio 面板归位重载后只读探针通过（视频概览控件 1 个可用），next/batch 均 `no_candidate`，未领取、未生成；待下载暂存 0 项。
- 清理：`prune --apply` **133 份（95 artifact + 38 converted-source-png）/ 1,025,593,344 allocated bytes / `issues=[]`**（回执 `retention-20270102T131419199101.json`）；失败项与审计记录保留。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布收集内容到公开网站；未改共享管线、未新增排程或付费服务。
- 待本人定：① 本轮 1 条 failed 是否授权逐条 retry；② 演示文稿首选抓取 19/19 回退与首轮图片下载网络失败是否授权排查共享管线；③ 更早 failed 的重试授权仍未使用。
- 详情：[sessions/2027-0102-collect-resources.md](sessions/2027-0102-collect-resources.md)；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20270102T0740-scheduled/batch-report.json`。

## 1750 收集端：20 次 claim 得 18+2，来源与产物核对 18/18，一条交付补推成功（2026-12-31 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`（公共库选题清单 2026-12-30 18:31 生成），候选 2454，当日 claim 0。claim 20/20 用尽：**ledger ready 18、failed 2、remaining 0**；18 份全部推到 AI-Life-Mentor `origin/main` 并逐字节核对（18/18），合同、来源归属、产物核对均 18/18。思维导图全部展开（深度 3×17、4×1，折叠 0，节点 33–61）；18 份 PPTX 6–15 页且中文 OCR 全过（916–3878 字）；信息图均 2720×1530。
- 工作本：复用 f2f44865「Learn About Games 工作本 2026-12」（开始 19 来源/51 卡，结束 39 来源；未轮换）；20 条到达导入的候选全部新导入、无复用（5 条 URL 占位后正确解析）。
- 失败 2 条：export ×1（`youtube-0GROVGdetG4` 导图查看器首点无帧、再点 `card not found`）；upload ×1（`youtube-j-5BaEoSU8Y` 三项已导出，上传导图 WebP 时 GitHub Contents API PUT EOF）。均按 producer 记 failed，未自动重试。
- **运行事件**：第 14 条 `youtube-YHbZJeeZ1aw` 发布 ready 后交付 push 报 `SSL_ERROR_SYSCALL`，仅重跑交付脚本 rc=0 并回读确认（未重调 NotebookLM）；处理满 6、12、18 条时三次例行重开 headed Chrome 均首次恢复；19 条进入导出示文稿的候选全部回退查看器下载并成功导出；来源身份守卫未触发中止。独立核对首轮 1 条导图下载 `IncompleteRead`，经已认证 `gh api` 复查通过，最终 18/18。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划仅 Venba 且已有 ready 视频记录；只读探针通过（视频概览控件 1 个可用），next/batch 均 `no_candidate`，未领取、未生成；待下载暂存 0 项。
- 清理：`prune --apply` **126 份（90 artifact + 36 converted-source-png）/ 985,247,744 allocated bytes / `issues=[]`**（回执 `retention-20261231T174319329862.json`）；失败项与审计记录保留。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布收集内容到公开网站。
- 待本人定：① 本轮 2 条 failed 是否授权逐条 retry；② 演示文稿首选抓取持续回退、导图导出丢帧与 GitHub 上传 EOF 是否授权排查共享管线；③ 更早 failed 的重试授权仍未使用。
- 详情：[sessions/2026-1231-collect-resources.md](sessions/2026-1231-collect-resources.md)；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261231T0740-scheduled/batch-report.json`。

## 1238 收集端：轮换新工作本后 20 次 claim 得 11+9，来源占位/导出/上传失败分散（2026-12-30 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`（公共库选题清单 07:10 更新），候选 2454，当日 claim 0。claim 20/20 用尽：**ledger ready 11、failed 9、remaining 0**；11 份全部推到 AI-Life-Mentor `origin/main` 并逐字节核对（11/11），合同、来源归属、产物核对均 11/11。思维导图全部展开（深度 3×10、4×1，折叠 0，节点 36–72）；11 份 PPTX 7–15 页且中文 OCR 全过（601–2848 字）；信息图均 2720×1530。
- **工作本轮换**：旧本 `a136176d` 已达来源上限（501 来源，添加来源禁用，页面显示「此笔记本已达到来源数量上限」）。按技能确认无可复用本且可创建后，新建 `f2f44865`「Learn About Games 工作本 2026-12」（0 来源 0 卡片），旧本原样保留。默认 `NOTEBOOK_URL` 改指新本（82c2a21）。
- **本轮修复（已推送公开主分支）**：空本演示文稿门禁推迟（82c2a21）、思维导图查看器首点丢帧再点一次（5fdfeb5）、演示文稿回退 `card not found` 重载再试（3848444→277df60→6ce6d46；中间一次 CI 因测试文件损坏失败，修正后通过，部署未跳过）。其余共享管线未改。
- 失败 9 条：export ×3（思维导图首点无查看器 1、思维导图仅 2 层 1、演示文稿回退 card not found 1）、generation ×1（演示文稿报未能生成）、isolate-source ×2（来源 URL 占位 >180 秒不解析）、summary ×1（420 秒后最新回答仅 8 字符）、upload ×1（SSL EOF）、另 1 条 export 因本轮补丁瑕疵（已修复，未 retry）。均按 producer 记 failed，未自动重试。
- 独立核对：匿名 GitHub API 403 后改用已认证 `gh api` 复查 22 张图，**11/11 全过**；来源归属以 oEmbed/导入/隔离三项为硬条件，摘要是否原样含英文标题仅记录为信息项。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划仅 Venba 且已有 ready 视频记录；只读探针通过（视频概览控件 1 个可用），next/batch 均 `no_candidate`，未领取、未生成；待下载暂存 0 项。
- 清理：`prune --apply` **77 份（55 artifact + 22 converted-source-png）/ 577,830,912 allocated bytes / `issues=[]`**（回执 `retention-20261230T124809049530.json`）；失败项与审计记录保留。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布收集内容到公开网站。
- 待本人定：① 本轮 9 条 failed 是否授权逐条 retry；② 来源 URL 占位长期不解析、演示文稿抓取回退偶发失败、上传 SSL EOF 是否授权继续排查共享管线；③ 更早 failed 的重试授权仍未使用。
- 详情：[sessions/2026-1230-collect-resources.md](sessions/2026-1230-collect-resources.md)；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261230T0740-scheduled/batch-report.json`。

## 0750 收集端：3 次 claim 全在 import-source 失败；工作本达到来源数量上限，余 17 次未领（2026-12-29 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`（公共库选题清单 07:10 更新），候选 2454，当日 claim 0。claim 3/20：**ledger ready 0、failed 3、remaining 17**；`youtube-8aXYkOjNsWI`、`youtube-P-WP1yMOkc4`、`youtube-3vct13OhIio` 均在 claim 后于 `import-source` 失败（`nblm-add-youtube.cjs` 报 `STEP1: no dialog`），按 producer 记 failed，未自动重试。
- **根因确认**：只读诊断见页面文本「此笔记本已达到来源数量上限。升级」，「添加来源」按钮 `disabled=true`，可见对话框 0；来源面板 501 个复选框。不是生成额度提示；昨日末 3 条同因失败，跨全新浏览器重启未恢复。
- 连续 3 条同阶段失败触发既有连败保护 `repeated_stage_failure` 停批；未领取余下 17 条，未轮换工作本，未改共享管线。
- 独立核对：0 条 ready 可核对（`ready_audited=0`、`problems=[]`、`all_ok=false`）。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划仅 Venba 且已有 ready 视频记录；只读探针通过（已登录、视频概览控件 1 个可用），next/batch 均 `no_candidate`，未领取、未生成；待下载暂存 0 项。
- 清理：`prune --apply` **0 份 / 0 bytes / `issues=[]`**（回执 `retention-20261229T074827928174.json`）；未写 PKM、未建 Issue、未触发 Daily Check-in、未发布收集内容到公开网站。
- 待本人定：① 工作本 501 个来源已达来源数量上限，是否轮换、拆分或清理既有来源（页面显示「升级」提示，本轮未升级付费、未轮换）；② 本轮 3 条 failed 是否授权在解决容量问题后逐条 retry；③ 昨日 8 条 failed 重试仍待决定。
- 详情：[sessions/2026-1229-collect-resources.md](sessions/2026-1229-collect-resources.md)；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261229T0740-scheduled/batch-report.json`。

## 1628 收集端：20 次 claim 得 12+8、一条交付补推成功；末三条来源导入无对话框（2026-12-28 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`，候选 2454，当日 claim 0。claim 20/20 用尽：**ledger ready 12、failed 8、remaining 0**；12 份全部推到 AI-Life-Mentor `origin/main` 并逐字节核对（12/12），合同、来源归属、产物核对均 12/12。思维导图全部展开（深度 3×12，折叠 0，节点 41–66）；12 份 PPTX 11–14 页且中文 OCR 全过（1726–2843 字）；信息图均 2720×1530。Studio 卡 1582→1633；17 条到达导入的候选全部为新导入、无复用（最后 3 条在 claim 后于导入阶段失败）。
- 失败 8 条：upload ×2（`youtube-nVeihUFtEkg` urlopen SSL EOF；`youtube-YISKcRDcDJg` GitHub Contents API 上传思维导图 PUT EOF），export ×3（`youtube-tSyt0alpoyg` 导图查看器帧未出现；`youtube-u2jP0vTpAow` 演示文稿回退 `card not found`；`youtube-CsEarIi8RCQ` 演示文稿回退 300 秒内无完整 PPTX），import-source ×3（`youtube-2VwTVIEge1g`、`youtube-ZR_JBgNEeVM`、`youtube-1-4oEp9iluE` 浏览器重启后来源导入 `STEP1: no dialog`）。均按 producer 记 failed，未自动重试。
- **运行事件**：第 14 条 `youtube-_jsHtHZ0PcA` 发布 ready 后单文件交付 push 报 `LibreSSL SSL_ERROR_SYSCALL`，ledger 保持 ready；14:35 仅重跑交付脚本 rc=0 并回读确认（未重调 NotebookLM）；supervisor 的 ready 计数 11 不含该条，最终 ready 与交付均为 12。处理满 6、12、18 条时三次例行重开 headed Chrome 均在第 1 次面板检查恢复；末三条来源导入无对话框，连续 3 条触发 `repeated_stage_failure`，此时 20 次 claim 已用尽。16 条进入导出，演示文稿首选页面抓取均回退查看器下载；14 条导出成功、2 条回退失败。独立核对先遇匿名 GitHub API 403 限流与 SSL EOF，改用已认证 `gh api` 经既有本机代理分两次重查图片，最终 12/12 通过。共享管线未改；来源精确性守卫仍仅在本轮 runs 目录包装器。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划仅 Venba 且已有 ready 视频记录；只读探针通过（已登录、视频概览控件 1 个可用），next/batch 均 `no_candidate`，未领取、未生成；待下载暂存 0 项。
- 清理：`prune --apply` **84 份 / 654,413,824 allocated bytes / `issues=[]`**（回执 `retention-20261228T162517297360.json`）；失败项与审计记录保留。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布收集内容到公开网站。
- 待本人定：① 8 条 failed 是否授权逐条 retry；② 工作本 1633 张卡（起始 1582）是否轮换或拆分；③ 是否授权排查来源导入重启后无对话框、演示文稿抓取持续回退及偶发失败、GitHub 上传/读回 EOF，以及来源标题模糊匹配误复用风险（本轮精确守卫未改共享代码）。
- 详情：[sessions/2026-1228-collect-resources.md](sessions/2026-1228-collect-resources.md)；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261228T0740-scheduled/batch-report.json`。

## 1603 收集端：17 次 claim 得 12+5、来源误配在发布前拦下；Studio 空列表停批余 3 条（2026-12-26 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`，候选 2454，当日 claim 0。claim 17/20：**ledger ready 12、failed 5、remaining 3**；12 份全部推到 AI-Life-Mentor `origin/main` 并逐字节核对（12/12），合同、来源归属、产物核对均 12/12。思维导图全部展开（深度 3×9、4×3，折叠 0，节点 39–121）；12 份 PPTX 11–14 页且中文 OCR 全过（1,570–2,611 字）；信息图均 2720×1530。来源 448→464，12 条 ready 均新导入、无复用（9 条 URL 占位后正确解析）。
- 失败 5 条：`youtube-B78nGssBCHo` / `youtube-hwVD8aFrgFY` / `youtube-M0uuDsjy4b0` upload（3 条导出已齐，上传遇 GitHub API/SSL EOF）；`youtube-Md8l_GK9Sfg` export（deck 两条路径 `card not found`）；`youtube-V3PiM1y3jRI` isolate-source（**来源误配**：候选与 YouTube oEmbed 标题为 `Ethics in the Game Industry`，复用的旧来源为 `Motherhood in the Game Industry`，摘要与卡片基于错误来源）。第 12 条在导出/发布前人工中止，producer `fail` 记 `isolate-source`，**没有 ready、没有交付误配产物**；已按 producer 保留失败记录，均未自动重试。
- **运行事件**：第 2 条 `youtube-Zzxf9pWpWx4` 发布后交付 push 报 `SSL_ERROR_SYSCALL`，ledger 保持 ready，08:34 只重跑交付脚本 rc=0 并回读确认（未重调 NotebookLM）。第 12 条后其余候选改走本轮 runs 目录内的来源精确性守卫包装器（`run-item-guarded.py`），遇 `reused=true` 或标题不一致即发布前中止；共享管线未改。第 10 条 Studio 空列表刷新 6 次后恢复；第 6 条后例行重启成功。第 18 条 `youtube-t8vplu0JXR4` claim 前 Studio `panel=true / createButtons=10 / count=0`（未耗 claim），两次有限重开 headed Chrome 并在退出后冷却强制 reload 仍为 0 卡；按运行级 `browser_restart_failed` 停批，未领取第 18–20 条（`t8vplu0JXR4`、`Xl_mWNFpqec`、`GaK69kwk3m4`）。收尾页面仍已登录、来源面板可读（来源 464）；未轮换 Notebook。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划仅 Venba 且已有 ready 视频记录；只读探针通过（已登录、视频概览控件 1 个可用），next/batch 均 `no_candidate`，未领取、未生成；待下载暂存 0 项。
- 清理：`prune --apply` **84 份 / 641,257,472 bytes / `issues=[]`**（回执 `retention-20261226T160144897982.json`）；失败项与审计记录保留。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布收集内容到公开网站。
- 待本人定：① 5 条 failed 是否授权逐条 retry；② 第 18–20 条是否待 Studio 恢复后补跑，约 1500+ 卡 / 464 来源的工作本如何恢复、轮换或拆分；③ 是否授权修共享管线 `source_identity_ok`/`title_matches` 对相近标题误判为同一来源（本轮已在发布前拦下），并排查 deck 首选导出持续回退、上传 SSL EOF 与 Studio 空列表。
- 详情：[sessions/2026-1226-collect-resources.md](sessions/2026-1226-collect-resources.md)；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261226T0740-scheduled/batch-report.json`。

## 2036 收集端：图文 16+4、来源/产物核对 16/16，Option 1 首次自然轮全链通过（2026-12-25 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`，候选 2454，当日 claim 0。claim 20/20 用尽：**ledger ready 16、failed 4、remaining 0**；16 份均推至 AI-Life-Mentor `origin/main` 并逐字节核对（16/16）；合同、来源归属、产物核对均 16/16，思维导图全部展开（深度 3×15、4×1，折叠 0；16 份 PPTX 中文 OCR 均通过）。**Option 1 首次自然轮全链跑通**：图片 WebP 至 `LAG-Images-01`、PPTX 至 Google Drive；独立核对经远端 API 复核。来源 428→448，20/20 新导入、无复用；12 条 URL 占位均正确解析。
- 失败 4 条：`youtube-bfw5B7wZjrE` / `youtube-lZE7Vv2Opuw` export（deck 回退路径 `card not found`）、`youtube-FEK8Ggg2xxQ` upload（查询 `LAG-Images-01` API EOF）、`youtube-kODJsQGXanU` export（导图 viewer 帧未出现）；均按 producer 记 failed、未自动重试。本轮演示文稿首选页面网络栈抓取对所有进入导出条目回退到查看器下载；该回退保住 16 份。
- **运行事件**：`youtube-qU2xxIzUlyA` 发布后交付 push 拉取远端遇 `SSL_ERROR_SYSCALL`，ledger 保持 ready；只重跑交付脚本 rc=0，远端回读一致（未重调 NotebookLM）。`library-order.json` 18:31 更新导致原预检第 20 位 `youtube-LnCOkQ-f8AQ` 在 claim 前被拒（未耗 claim）；保存新 `preflight-continuation.json` 后以新首位 `youtube-kODJsQGXanU` 用掉最后 1 次 claim，在 export 失败。3 次 claim 前浏览器阻断（未耗 claim）及 3 次例行重开浏览器均恢复；收尾 1477 卡 / 448 来源。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划仅 Venba 且已有 ready 视频记录；只读探针通过，next/batch 均 `no_candidate`，未领取、未生成；待下载暂存 0 项。
- 清理：`prune --apply` 112 份 / 906,379,264 bytes / `issues=[]`（回执 `retention-20261225T195104049194.json`）；未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。
- 待本人定：① 4 条 failed 是否授权逐条 retry；② 工作本 1477 卡 / 448 来源是否轮换或拆分；③ 是否授权排查 deck 首选导出全回退、2 条回退 card not found、1 条图床 API EOF、1 条导图 viewer 帧超时（共享管线本轮未改）。
- 详情：[sessions/2026-1225-collect-resources.md](sessions/2026-1225-collect-resources.md)；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261225T0740-scheduled/batch-report.json`。

## 1205 系统性修复：大工作本 CDP 超时、短核验回答漏计、连败保护跨调用重置（2026-12-24 · 决策：無涘「为什么失败了，系统性修复」｜记录：DSH）

- **根因 1（8 条导图导出 + claim 前 Studio 读卡超时）**：适配器把单条 `Runtime.evaluate` 写死 45/60/90 秒；1417 卡工作本在信息图导出/关闭查看器/重载后首次读卡需 150–165 秒，首读超时后页面仍忙，下一调用再超时级联。新增 `automation/browser/lib/cdp-timeout.cjs` 统一默认 240 秒（`LAG_CDP_COMMAND_TIMEOUT_MS` 可覆盖，1–600 秒），15 个 `nblm-*.cjs` 与 `asset-capture.cjs` 全接入；导出调用的 studio-list 子进程上限改 3×；运行器外层超时同步放宽。**真机只读复测**：修复前信息图→导图 122.66 秒失败；最终代码同链路 168.29 秒成功（导图层深 3、折叠 0、2664×6053）；导出后读列表 150.45 秒、强制重载 165.26 秒均成功（1417 卡）。
- **根因 2（`youtube-6CrX9B3HQAw` summary 失败）**：ask/extract 旧计数把回答限定为“含 `来源边界` 且 >800 字”，漏掉真实存在且判定通过的 1,344 字 Fallout 核验回答（“是的，来源明确提到了 Fallout…”）；摘要本身已成功。新增 `automation/browser/lib/chat-answers.cjs` 统一选择器（仅助手卡片），ask/extract 共用；extract 增加 `--min-length`（摘要默认 800，核验传 1）。真机只读新选择器数 10 条助手（旧过滤 9 条）并看到该回答；`--suspect-verdict` 实际返回 `passed:true`；真实 extract 在新计数下成功抽取最新摘要。
- **根因 3（连败保护被重置）**：`fail_streak` 原为 driver 进程内变量，每次 claim 前 Studio 阻断（rc=3、不耗 claim）后 supervisor 重启即归零，导致连续 3 条/全天 8 条导出失败仍未停。新增 `automation/fail_streak.py`，把北京日期、stage、count 原子写入状态目录 `batch-fail-streak.json`（无正文/凭据），`run-notebooklm-batch.sh` 启动读取、失败更新、成功清零，达到阈值时在开浏览器和 claim 前输出 `BATCH_STOP repeated_stage_failure ... (persisted)`。预置 count=3 的隔离测试 rc=0 且立即停，不耗 claim。
- **验证**：Python 108 tests OK（含 fail_streak 5）；Node automation 22 tests OK（含新 chat-answer 4、cdp-timeout 3，原 isolate DOM 16 通过）；`npm test` 276 tests / 28 files 通过（含 recovery wrapper 2）；`npm run check` 0 errors / 0 warnings；`bash -n` 与全部 `node --check` 通过。浏览器诊断已关闭，未发问、未生成、未领取新 claim。
- **未做/边界**：上午 9 条 failed 未自动重跑（需逐条授权），既有 ledger、ready 与上午 batch report 未改；修复不改变并发 1、零自动重试与 v2 合同；未跑完整 claim→上传→发布端到端，下一次自然轮或授权重跑再验。工作本仍为 1417 卡 / 429 来源，容量增长需本人决定是否轮换/拆分/清理（单命令上限 600 秒）。
- 详情：`ProjectInfo/sessions/2026-1224-systemic-recovery.md`；只读诊断证据 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261224T0740-scheduled/diag/`、`diag2/`、`diag3/`。

## 1000 收集端：导图导出连续超时后主动停批，9 claim 全失败、视频无候选（2026-12-24 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`（公共库选题清单已启用），候选 2454，当日 claim 0。09:54 在领取第 10 个候选前主动停批：**claim 9/20，ledger ready 0、failed 9，剩余 11**；8 条在 `export` 阶段同为 `MINDMAP_FAIL: cdp timeout Runtime.evaluate`（导图已生成但导出失败，均按技能记 failed），另 1 条 `summary` 仅拿到 11 条回答（要求 ≥12）。全部 9 条 `import-source.reused=false`，来源 420→429（+9）；Studio 卡片 1393→1417（+24，8 条生成×3 张）。没有 ready、上传、交付或可确认可用的新内容；Option 1 上传本轮未被触发。
- **停止判断**：最后连续 3 个已 claim 候选 `youtube-9O9Q8OVWrFA`、`youtube-r-gxa2Z3rOs`、`youtube-ILFzKNLAwVQ` 同阶段导出失败，全天 8/9 命中；脚本 `STOP_AFTER_REPEATED_FAILS=3` 因每段都先被下一个候选的 claim 前 Studio 读取超时（rc=3、不耗 claim）结束而按调用重置，未自动停。按该保护的本意，本会话不重启绕过，保留余下 11 次 claim。`preflight-after-batch=ready_to_claim`（claimed_today=9）。全批 8 次 claim 前阻断、7 个被挡候选后补齐领取、第 8 个 `youtube-mbOPAHwQmhk` 未领取；未改共享脚本、ledger 或配置。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划 `learning/plan.json` 只有 1 条材料（Venba）且已有 `ready` 视频记录 `venba-video-20261110.json`；重开 headed Chrome 探针通过（1417 卡、187 张视频卡、429 来源、1 个可用「视频概览」控件），`next` 与驱动 rc=0 仍 `no_candidate`；未领取、未生成、未耗视频 quota，未出现配额提示。
- 独立核对：`ready-verification.json` 中 `ready_audited=0`、`problems=[]`、`all_ok=false`（没有可核对对象）；AI-Life-Mentor 收件箱本轮无新增或变更，未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。
- 清理：`prune-delivered-notebooklm.py --apply` 成功，**0 份移除 / 0 bytes / `issues=[]`**（回执 `retention-20261224T095856656590.json`）；失败目录、报告和 ledger 保留。
- 待本人定：① 工作本现 1417 卡 / 429 来源，连续导图导出超时，是否轮换、拆分或清理；② 本轮 9 条 failed 是否授权重跑（需逐条 `retry` 旧 `generation_run_id`，本轮未自动重试）；③ 是否授权排查导图导出 CDP 超时、claim 前 Studio 读卡超时及同阶段连败保护跨 driver 计数（共享管线；本轮未改）；上轮来源复用与工作本轮换仍待定。
- 详情：`ProjectInfo/sessions/2026-1224-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261224T0740-scheduled/batch-report.json`。

## 1336 收集端：图文 5+15、来源核对 4/5（1 条误复用待隔离）、视频阶段无候选（2026-12-23 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`（公共库选题清单已启用），候选 2454，当日 claim 0。claim 20/20 用尽：**ledger ready 5、failed 15**；5 份均推到 AI-Life-Mentor `origin/main` 并逐字节核对（5/5），合同复核 5/5、产物 15/15 与上传记录一致（PNG 2720×1530、导图宽 2664、展开深度 3 折叠 0；PPTX 12–14 页且均有中文页面）。**来源核对仅 4/5**：`youtube-WS82R3o2dts` 的 `import-source` 为 `reused=true`，复用了 12-20 `youtube-KbFs9ghIIEI` 失败尝试留下的另一个视频来源；其摘要/产物基于旧来源，摘要引用的不是 WS82 完整标题。已交付的 `notebooklm-resources/2026-1223-0854-design-fundamentals.json` 列为**待消费端 quarantine**，不计入可确认可用的 4 条；未改 ledger/已交付文件。同日另有 1 条 failed（`youtube-lv3YqqWs0qU`）复用 12-22 `youtube-ZLw6Mx5VgaM` 的来源但导出失败，未产生 ready/交付产物；20 次 claim 中 2 次复用、18 次新导入，与来源 402→420 一致。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划 `learning/plan.json` 只有 1 条材料（Venba）且已有 `ready` 视频记录 `venba-video-20261110.json`；基本批次结束后重开 headed Chrome，只读探针通过（1393 卡、187 张视频卡、420 来源、1 个可用「视频概览」控件），驱动 rc=0 仍 `no_candidate`，未领取、未生成、未耗视频额度。
- **运行级事件**：19 次 claim 前 `studio-read` 阻断（rc=3、未耗 claim），重开 headed Chrome 后均恢复并补领（19/19）。共享 `run-notebooklm-batch.sh` 在 12:04–12:27 被并行编辑；12:24:39、12:38:29 两次驱动 bash 语法错误（rc=2），supervisor 重启后续跑；12:27 起 `storage_mode=legacy`。5 条 ready 均产生于 10:04 前（最后一条 10:04:00 ready）的原 legacy/PicGo 路径；本会话未改共享管线。
- 失败 15 条全部在 `export`：导图导出 CDP 超时 12、导图层深仅 2 共 1 条（`lv3YqqWs0qU`）、演示文稿备用下载 CDP 超时 1 条（`Sco0iou_q1E`）、信息图 viewer 无 lh3 资产 1 条（`pUXS9snrZE4`）。均按 producer 记 failed，未自动重试。
- 清理一次成功：99 份（35 份 artifact + 64 份 OCR 幻灯片 PNG）/ 401,248,256 allocated bytes，0 issues（回执 `retention-20261223T133350691410.json`）。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。
- 待本人定：① 是否隔离并重采 `youtube-WS82R3o2dts`（来源误复用，隔离前不能消费）；② 15 条 failed 是否授权重跑；③ 工作本 1393 卡 / 420 来源是否轮换或拆分，是否授权给 `title_matches` 增加 video ID 硬校验（共享管线，本轮未改）；④ 上轮 `youtube-7LU0h2mJEtc` 遗留待定。
- 详情：`ProjectInfo/sessions/2026-1223-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261223T0740-scheduled/batch-report.json`。

## 1551 收集端：图文 18+2、视频阶段无候选；来源与产物核对 18/18（2026-12-22 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`（公共库选题清单已启用），候选 2454，当日 claim 0。claim 20/20 用尽：**ledger ready 18、failed 2**；18 份全部推到 AI-Life-Mentor `origin/main` 并逐条比对远端 blob 字节 sha256 一致（18/18），合同复核 18/18、独立来源核对 18/18 无问题（oEmbed 标题与导入/隔离来源一致；10 条导入占位 URL 随后正确解析）。思维导图「全部展开」深度 3–4、折叠 0；54/54 远端产物字节与 item runner 上传记录一致，18 份 PPTX 8–15 页且均有中文页面。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划 `learning/plan.json` 只有 1 条材料（Venba）且已有 `ready` 视频记录 `venba-video-20261110.json`；重开 headed Chrome、只读探针通过后运行驱动 rc=0，仍 `no_candidate`，未领取、未生成、未耗视频额度。
- **运行级事件**：18 次 claim 前 `studio-read` cdp timeout（rc=3、未耗 claim），重开 headed Chrome 后均恢复并补领；驱动日志 21 条 ITEM_FAIL = 2 条已 claim 失败 + 18 条 claim 前阻断 + 1 条 ready 条目交付瞬时失败。`youtube-W7-gIHOOues` 的交付推送 10:06 报 `SSL_ERROR_SYSCALL`，其提交后来被成功交付推送带上，15:36 只重跑交付步骤确认远端一致，未重调 NotebookLM；未改代理、账号或端点。
- 失败 2 条：`upload` ×1（`bce2ZORd-EU`，三件已生成导出，演示文稿上传返回 HTTP 500）、`isolate-source` ×1（`DFM5zbekZ7c`，目标来源匹配 0/391）。均按技能记 failed，未自动重试。
- 清理：首次 15:41:32 `ls-remote` 30 s 超时，保留全部；15:42:09 进程级代理环境一次重试成功，清理 126 份已验证副本 / 1,124,028,416 allocated bytes，0 issues（回执 `retention-20261222T154209485049.json`）。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。
- 待本人定：本轮 2 条 failed 是否授权重跑；工作本现 1333 卡（402 来源）是否轮换或拆分；上轮 `youtube-7LU0h2mJEtc` 的隔离/重采及 `title_matches` 年份校验仍待定。
- 详情：`ProjectInfo/sessions/2026-1222-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261222T0740-scheduled/batch-report.json`。

## 1613 收集端：图文 17+3、视频阶段无候选；来源核对 17/17 通过，代理出口切换致约半小时阻断（2026-12-21 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`（公共库选题清单已启用），候选 2454，当日 claim 0。claim 20/20 用尽：**ledger ready 17、failed 3**；17 份全部推到 AI-Life-Mentor `origin/main` 并逐条比对远端 blob 字节 sha256 一致（17/17），合同复核 17/17、独立来源核对 17/17 无问题（oEmbed 标题与导入/隔离来源一致；6 条导入占位 URL 随后正确解析）。思维导图「全部展开」深度 3–4、折叠 0；51/51 远端产物字节与本地一致，17 份 PPTX 均有中文页面。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划 `learning/plan.json` 只有 1 条材料（Venba）且已有 `ready` 视频记录 `venba-video-20261110.json`；未领取、未生成、未耗视频额度。首次驱动在浏览器已关闭时 CDP connect 报 `VIDEO_BATCH_FAIL: fetch failed`；重开 headed Chrome、只读探针通过后重跑 rc=0，仍 `no_candidate`。
- **运行级事件**：18 次 claim 前 `studio-read` cdp timeout（rc=3、未耗 claim），重开 headed Chrome 后均恢复并补领；驱动日志 21 条 ITEM_FAIL = 3 条已 claim 失败 + 18 条 claim 前阻断。约 08:53–09:30 现有代理出口为香港，NotebookLM 落 `location=unsupported`；09:28 出口恢复东京，重开同一隔离画像后 09:29:56 就绪、09:30 续跑；未改代理、账号或端点。
- 失败 3 条：`import-source` ×1（`f4Hdyl0avz8`，来源 180 s 未出现、`SOURCES_AFTER: []`）、`generation` ×1（`hB_amv0ptA0`，演示文稿卡 2700 s 未就绪、cards=0、CDP timeout）、`export` ×1（`COw9RObiK7c`，导图深度 2 不足 3，展开证据保留）。均按技能记 failed，未自动重试。
- 清理：首次 16:12:56 `ls-remote` 30 s 超时，保留全部；16:13:34 进程级代理环境一次重试成功，清理 119 份已验证副本 / 1,001,172,992 allocated bytes，0 issues（回执 `retention-20261221T161334262500.json`）。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。
- 待本人定：本轮 3 条 failed 是否授权重跑；工作本现 1276 卡（383 来源）是否轮换或拆分；上轮 `youtube-7LU0h2mJEtc` 的隔离/重采及 `title_matches` 年份校验仍待定。
- 详情：`ProjectInfo/sessions/2026-1221-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261221T0740-scheduled/batch-report.json`。

## 1445 收集端：图文 15+5（1 条来源误配待隔离）、视频阶段无候选；18 次 claim 前 Studio 阻断均重开恢复（2026-12-20 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`（公共库选题清单已启用），候选 2454，当日 claim 0。claim 20/20 用尽：**ledger ready 15、failed 5**；15 份全部推到 AI-Life-Mentor `origin/main` 并逐条比对远端字节 sha256 一致（15/15），合同复核 15/15 无问题（思维导图「全部展开」深度 3–4、折叠 0）。**来源核对仅 14/15**：`youtube-7LU0h2mJEtc`（2020 IGF/GDCA）的 `import-source` 误复用 2021 年颁奖礼来源（`youtube-i2su2NAjm9o` 12-13 失败尝试留下），摘要/产物基于 2021 年内容；已交付的 `notebooklm-resources/2026-1220-0905-practitioner-interviews-podcasts.json` 需消费端 quarantine，本轮未改 ledger/已交付文件，待本人决定。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划 `learning/plan.json` 只有 1 条材料（Venba）且已有视频记录；按技能不改按入库顺序补选，未领取、未生成、未耗视频额度。
- **运行级事件**：每条 ready 后下一次 claim 前 Studio 列表读取 `STUDIO_LIST_FAIL: cdp timeout Runtime.evaluate`（18 次、均 rc=3 未耗 claim），supervisor 重开 headed Chrome 18 次均恢复，18 个被挡候选全部在后续轮领取；驱动日志 23 条 ITEM_FAIL = 5 条候选失败 + 18 条 claim 前阻断。第一段监督 16 轮于 13:32:23 正常结束（preflight 仍 ready），第二段 13:32:33 续跑，第 20 轮 14:34:19 见 `daily_limit_reached` 停止。日志无 429/配额消息。
- 失败 5 条：export ×4（`3LUlcTKQ-4Y`、`KbFs9ghIIEI` 思维导图 cdp timeout；`nPaEUYZsFak` 演示文稿 cdp timeout Runtime.evaluate；`RCk0bipJx84` 演示文稿 cdp timeout Page.enable）、isolate-source ×1（`ledzya1YVSg` 保留来源匹配 0/352）。均按技能记 failed，未自动重试。
- 清理 105 份已验证媒体副本 / 859,803,648 字节（一次成功，回执 `retention-20261220T143856216525.json`，0 issues）。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。
- 待本人定：① 对 `youtube-7LU0h2mJEtc` 已交付坏件做消费端隔离，是否重采；② `title_matches`/`source_identity_ok` 增加年份等硬校验（改共享管线需授权）；③ 5 条 failed 是否授权重跑；④ 工作本 1219 卡（364 来源）是否轮换。
- 详情：`ProjectInfo/sessions/2026-1220-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261220T0740-scheduled/batch-report.json`。

## 1427 收集端：图文 7+13、视频阶段无候选；Studio/CDP 退化与 9 次 claim 前阻断（2026-12-18 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`（公共库选题清单已启用），候选 2454，当日 claim 0。claim 20/20 用尽：**ready 7、failed 13**；7 份全部推到 AI-Life-Mentor `origin/main` 并逐条比对远端字节 sha256 一致（7/7），合同复核 7/7 无问题（思维导图「全部展开」深度 3–4、折叠 0）。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划 `learning/plan.json` 只有 1 条材料（Venba，`2026-1108-0811-narrative-expression.json`）且已有 `ready` 视频记录 `venba-video-20261110.json`；按技能不改按入库顺序补选，未领取、未生成、未耗视频额度。浏览器探针 Studio 面板 true / 10 个新建按钮 / 1162 卡含 187 张视频卡，视频概览控件可用。
- **运行级事件**：前 9 次 claim 产出 7 ready + 2 failed（hVRdKoxvruA `generation`、xDRPfTpnHzY `summary`），gh3fn0tvyog 于 11:17 成为最后一条 ready。09:44:58 驱动按每 6 条重开浏览器，09:46:17 恢复。10:36 起 Studio 面板/CDP 明显退化；11:19–13:59 发生 **9 次 claim 前 `studio-read` cdp timeout 阻断**（rc=3，未耗 claim），监督脚本重启 headed Chrome 9 次均恢复；先后被挡的 9 个候选均在下一轮补领（随后阶段失败，未重复领取）。驱动日志 22 条 `ITEM_FAIL` = 13 条已 claim 候选失败 + 9 条 claim 前阻断，不是 22 条候选失败。
- 失败 13 条：`export` ×10（8 条思维导图导出 `MINDMAP_FAIL: cdp timeout Runtime.evaluate`：`JrTjPxaDJgE`/`OTu_NlUisjY`/`Vpe7NqkmnzU`/`1WeZ3X_HZ6U`/`dReviFgx9bY`/`lGPdPZC6Xvk`/`4OQDLTdhTX8`/`VAlgoJYz068`；`MuScxiDIR5U` 演示文稿导出 `DECK_FAIL: card not found`；`oB1ocMxccCc` 思维导图展开后仍 5 节点折叠）、`summary` ×2（`xDRPfTpnHzY` 仅抽出 11 条、要求 12；`Fo-238XJaq8` 仅 10 条、要求 11）、`generation` ×1（`hVRdKoxvruA` `stacked_bar_chart` 卡 2700 s 未就绪，强制刷新 9 次后 cards=0）。均按技能记 failed，未自动重试；未改共享管线。
- 清理 49 份已验证媒体副本 / 437,473,280 字节（回执 `retention-20261218T142410529162.json`，0 issues）。前两次 `--apply` 因瞬时 GitHub 网络失败保留全部媒体（14:19:47 API EOF；14:23:30 `git ls-remote` 30 s 超时），第三次 14:24:10 恢复并成功；失败回执保留。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。
- 待本人定：13 条 failed 是否授权重跑；工作本已 1162 卡（187 张视频卡），是否轮换；Studio/CDP 反复退化与导图导出超时是否后续排查。
- 详情：`ProjectInfo/sessions/2026-1218-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261218T0740-scheduled/batch-report.json`。

## 1500 收集端：图文 13+7、视频阶段无候选；两次 claim 前面板阻断后重开恢复（2026-12-17 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`（公共库选题清单已启用），候选 2454，当日 claim 0。claim 20/20 用尽：**ready 13、failed 7**；13 份全部推到 AI-Life-Mentor `origin/main` 并逐条比对远端字节 sha256 一致（13/13），合同复核 13/13 无问题（思维导图「全部展开」深度 3–4、折叠 0）。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划 `learning/plan.json` 只有 1 条材料（Venba）且已有视频记录；按技能不改用入库顺序填配额，未领取、未生成。浏览器探针 Studio 面板 true / 10 个新建按钮 / 1108 卡含 187 张视频卡。
- **运行级事件**：10:31:47 `hXgG3IQLI_w` 与 13:44:17 `E2pYKwdo2Ww` 被 `studio_unavailable` 挡在 claim 前（面板不渲染 / studio-read CDP 超时，均未耗 claim），重开浏览器后 10:47:55、13:46:00 恢复并补领成功。10:06:37 `ARBNHvxiwiU` 的 `publish-notebooklm-resource.sh` push 报 `LibreSSL SSL_ERROR_SYSCALL`（`ITEM_FAIL stage=deliver`，ledger 保持 ready，本地提交 `411690a6`/`2c3ea5a9`）；11:06:21 `hXgG3IQLI_w` 成功推送把它带上，`origin/main` 文件与 13/13 远端复核通过，未重调 NotebookLM。驱动按每 6 条在 09:47:05、12:51:38 两次重开浏览器均恢复。
- 失败 7 条：export ×4（`XTu1_EDwWYs`/`Zp4tJQJKIPs` 思维导图导出：前者展开后仍 5 节点折叠，后者 viewer 帧未出现；`h6rFEiW-v8Y`/`JBp8zvLVsgg` 演示文稿查看器下载 300 s 内无完整 pptx）、generation ×1（`LxWq65CZBU8` 演示文稿 2700 s 未出卡）、isolate-source ×1（`P7SDByLlCHw` 保留目标匹配 0/311 来源）、upload ×1（`oRHl2PLKwfY` 信息图上传后下一步 `urlopen EOF`）。均按技能记 failed，未自动重试。
- 清理 91 份已验证副本 / 768,180,224 字节（回执 `retention-20261217T145150657142.json`），0 issues。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。
- 待本人定：7 条失败是否授权重跑；工作本 1108 卡是否轮换。
- 详情：`ProjectInfo/sessions/2026-1217-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261217T0740-scheduled/batch-report.json`。

## 1435 收集端：图文 17+3、视频阶段无候选；一次推送瞬时失败自愈（2026-12-16 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`（公共库选题清单已启用），候选 2454，当日 claim 0。claim 20/20 用尽：**ready 17、failed 3**；17 份全部推到 AI-Life-Mentor `origin/main` 并逐条比对远端字节 sha256 一致（17/17），合同复核 17/17 无问题（思维导图「全部展开」深度 3–4、折叠 0）。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划 `learning/plan.json` 只有 1 条材料且已有视频记录；按技能不改用入库顺序填配额，未领取、未生成。
- **运行级事件**：10:10:19 `Poi67i2GDns` 被 `studio_unavailable` 挡在 claim 前（panel=false、reload 无效，未耗 claim），重开浏览器后 10:12:51 补领（后因 generation 超时失败）。11:39:25 `XodIFnxCcPQ` 的 `publish-notebooklm-resource.sh` push 报 `LibreSSL SSL_ERROR_SYSCALL`（`ITEM_FAIL stage=deliver`，ledger 保持 ready，本地提交 `2b887e56`）；下一条 11:59:07 推送把它带上，`origin/main` 文件与 17/17 远端复核通过，未重调 NotebookLM。驱动按每 6 条在 09:36:26、12:38:02、14:27:52 三次重开浏览器均恢复。
- 失败 3 条：`Poi67i2GDns` generation（信息图 2700 s 未出卡，已知 `classify_cards` 同名错误行盲区，未改管线）；`r8_8wotJOUM` export（演示文稿导出两路 `card not found`）；`9rOtJCUDjtQ` export（思维导图展开后 `MINDMAP_FAIL: 5 node(s) still collapsed`）。均按技能记 failed，未自动重试。
- 清理 119 份已验证副本 / 999,018,496 字节（回执 `retention-20261216T143230837152.json`），0 issues。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。
- 待本人定：3 条失败是否授权重跑；工作本 1051 卡是否轮换。
- 详情：`ProjectInfo/sessions/2026-1216-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261216T0740-scheduled/batch-report.json`。

## 1549 收集端：图文 12+8、视频阶段无候选；代理隧道中断约 50 分钟（2026-12-15 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`（公共库选题清单已启用），候选 2454，当日 claim 0。claim 20/20 用尽：**ready 12、failed 8**；12 份全部推到 AI-Life-Mentor `origin/main` 并逐条比对远端字节 sha256 一致（12/12），合同复核 12/12 无问题（思维导图「全部展开」深度 3–4、折叠 0）。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划 `learning/plan.json` 只有 1 条材料且已有视频记录；按技能不改用入库顺序填配额，未领取、未生成。
- **运行级中断**：~11:50–12:41 代理隧道中断（Clash 内核在、7897 在监听，但节点延迟全部 504 Timeout；经代理与直连 github 均失败，Chrome 落 `chrome-error`）；监督脚本等到 12:26:14 有界停止，12:41:37 隧道恢复后自动续跑，未丢 claim。11:51:38 与 13:00:39 两次 Studio 面板不渲染均挡在 claim 前（重开浏览器后补做成功）。全天分 3 段。
- 失败归类 8 条：`export` ×3、`generation` ×2、`isolate-source` ×1、`summary` ×1、`upload` ×1。两条 generation 是已知 `classify_cards` 同名错误行盲区——错误卡早已出现却空等到 2700 s；本轮未改管线、未自动重试。
- 清理 84 份已验证副本 / 673,042,432 字节（回执 `retention-20261215T154745186607.json`），0 issues。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。
- 待本人定：8 条失败是否授权重跑；工作本 985 卡是否轮换。
- 详情：`ProjectInfo/sessions/2026-1215-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261215T0740-scheduled/batch-report.json`。

## 1345 收集端：图文 11+9、视频阶段无候选；Studio 面板三次停止与本地代理交付（2026-12-14 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`，`order=library`（公共库选题清单已启用、指纹与目录一致），候选 2454，当日 claim 0。claim 20/20 用尽：**ready 11、failed 9**；11 份全部推到 AI-Life-Mentor `origin/main` 并逐条比对远端字节 sha256 一致（11/11），合同复核 11/11 无问题（思维导图「全部展开」深度 3–4、折叠 0）。
- 视频阶段 `no_candidate`（0 ready / 0 failed）：计划 `learning/plan.json` 只有 1 条材料且已有视频记录；`PWE-Harness` 于 2026-12-14 00:15 的 `ce72f8a` 去掉「按最近入库补选」兜底，私人视频只认计划点选。按技能不改用入库顺序填配额，未领取、未生成。
- **运行级问题＝Studio 面板不渲染**（`panel=false`、`createButtons=0`，reload 无效），三次都发生在连续生成若干条之后，重开浏览器才恢复；驱动把它当 `studio_unavailable` 停在 claim 之前，未耗 claim。三个分段 07:46–09:36 / 09:55–10:33 / 10:35–13:44，第三段由运行级监督脚本按「面板不渲染即重开浏览器」补完，止于 `daily_limit_reached`。账目闭合，无 `generating` 孤儿。另记录一处自伤：09:50 停后台任务时进程组连带关掉 Chrome（该刻无在跑条目，未丢 claim），09:53 重开。
- 失败归类 9 条：`export` ×3（导图 viewer 帧缺失、演示文稿导出超时/失败，产物卡均已生成）、`isolate-source` ×4（多在重开浏览器后的首条）、`summary` ×1（抽取回答条数不足）、`generation` ×1（信息图 2700 s 未出卡，同期面板 0 卡）。按技能保留 failed、未自动重试，产物仍留在工作本。
- **网络**：直连 `github.com:443` 间歇超时（75 s 连接失败、`SSL_ERROR_SYSCALL`），经 `127.0.0.1:7897` 立即成功。为让仍在跑的进程完成交付，在 **AI-Life-Mentor 仓库本地** 设 `http(s).proxy`（`.git/config`，不进提交、不改全局）；第 1 条推送因此失败一次，其后交付全部一次成功。`prune` 首跑因同样直连超时拒绝删除，加 `http(s)_proxy` 重跑完成。
- 清理 77 份已验证副本 / 666,955,776 字节（回执 `retention-20261214T135642660988.json`），0 issues。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。
- 待本人定：9 条失败是否授权重跑；AI-Life-Mentor 仓库本地代理配置是否保留；工作本 934 卡是否轮换或拆分。建议把「面板 0 卡」在驱动里改判为浏览器级重启信号。
- 详情：`ProjectInfo/sessions/2026-1214-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261214T0740-scheduled/batch-report.json`。

## 1558 收集端：图文 15+5、视频 11+13；浏览器 TTL 关窗与视频对话框前置状态（2026-12-13 · 决策：無涘长期授权｜记录：DSH）

- claim 20/20 用尽：**ready 15、failed 5**；15 份全部推到 AI-Life-Mentor `origin/main` 并逐条比对远端 blob 与本地 sha256 一致（15/15），合同复核 15/15 无问题（思维导图查看器「全部展开」深度 ≥3、折叠 0）。
- 视频：**11 条 ready**（62.1–73.4 s，4.7–13.1 MB，Learn API 回读 `ready`）、9 条 `source_not_in_notebook`（工作本 251 来源 / 881 卡）；无配额提示。
- **两个运行级根因**（都不是代理中断；当时经 7897 访问 github 与 notebooklm 均 200）：
  - 10:46 浏览器被**自身 1 小时 TTL** 关闭（驱动 `restart_browser` 未传 `LAG_BROWSER_TTL_SECONDS`，`launch.cjs` 默认 3600 s）→ 第 10 条 `isolate-source` 失败、第 11 条 `fetch failed`，驱动按 `studio_unavailable` 停批（未耗 claim）。重开 headed 浏览器并传 `LAG_BROWSER_TTL_SECONDS=43200` 后第二段 10 条走完。
  - 视频阶段首启每个候选 `dialog failed: no video-overview button`：Studio 面板停在某个产物查看器里，`nblm-studio-list --reload` 后按钮恢复；重启后 20 次迭代 11 ready、0 对话框失败。
- 交付：本 shell 无代理变量时 `git` 直连 github 会超时，交付步骤间或失败 5 次；交付脚本每次会把 inbox 未交付 ready 一并推送，后续成功即补齐，最后一份用**单条命令级** `http(s)_proxy` 重跑交付完成，未改共享 git 配置、未重新调用 NotebookLM。
- 失败归类：图文 5 条＝3 条 Marvel/Spider-Man 服务器端信息图/演示文稿失败（`6t_RPLbRlHY`、`OEaGEaCUq3g`、`r_rJJyIPrmM`）＋1 条摘要抽取 `EXTRACT_FAIL`（`cDOAueN6mIc`）＋1 条浏览器 TTL 导致的隔离来源失败（`i2su2NAjm9o`）；视频 4 条对话框缺陷失败（`Dm24XyRPMwg`、`OBusUGlnmWI`、`QIy6azKY3x0`、`oXZTz3oR30A`）。
- **未修缺陷（本轮不改共享管线）**：`classify_cards` 以「失败行键是否在基线出现过」判定新失败，工作本里同名错误卡已有重复，导致新失败被吞、空等 2700 s；视频阶段提交前没有「确保 Studio 处于列表态」的前置检查。
- 清理 105 份已验证副本 / 930,267,136 字节（回执 `retention-20261213T155919866045.json`），0 issues。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。
- 待本人定：5 条图文失败与 4 条视频记录是否授权重跑/重置；工作本 881 卡是否轮换或拆分。
- 详情：`ProjectInfo/sessions/2026-1213-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261213T0740-scheduled/batch-report.json`。

## 1805 收集端：图文 15+5、视频 16+4；代理隧道四次中断（2026-12-12 · 决策：無涘长期授权｜记录：DSH）

- claim 20/20 用尽：**ready 15、failed 5**；15 份全部推到 AI-Life-Mentor `origin/main` 并逐条比对远端 blob 与本地 sha256 一致；15 份思维导图都有查看器「全部展开」层级 3、折叠 0 的证据。独立合同复核 15/15 无问题。
- 视频：**16 条 ready**（60.2–72.4 s，4.5–9.8 MB，Learn API 回读有 `stream_url`）、4 条 `source_not_in_notebook` 失败（工作本 231 来源）；无配额提示。界面用量百分比未读到（无既有探针），已在报告写明。
- **本轮主要障碍是代理隧道间歇中断，不是 NotebookLM 本身**：系统代理 `127.0.0.1:7897` 仍在监听，但上游隧道在 08:16–08:22、09:40–09:54、12:22–12:23、13:47–13:53 四段返回 `000`，Chrome 落到 `chrome-error://chromewebdata/`（`ERR_CONNECTION_CLOSED`）；同期直连 GitHub 200。每次停批（`studio_unavailable`，不耗 claim）后等隧道恢复、重开 headed 浏览器核三探针再续跑，共五个分段跑完。未重启代理服务、未新建代理。
- 5 条失败里 4 条是隧道在导出中途断开造成的假失败（演示文稿卡已生成、`nblm-export-deck.cjs` 报 `card not found`）：`PK2IYgAsF5o`、`OALHn6W234Y`、`ijLaIZ2acSo`、`ajNSrTprWsg`；另 1 条 `frjgjp__4hk` 是 `isolate-source`。按技能未自动重试。
- 4 份 ready 的推送步骤首轮失败（HTTP2 framing / Recv failure / SSL timeout），只重跑交付步骤、未重新调用 NotebookLM：`0JhyaJP2gSA`、`ZKqu2y8PulE`、`fATEHq4Zv_Y`、`VhTFrp6pfJ0`。
- 清理 105 份已验证副本 / 964,468,736 字节（回执 `retention-20261212T175154388833.json`），0 issues。
- 待本人定：5 条 failed 是否重试；4 条来源缺失的视频材料是否把来源导回工作本；代理隧道反复中断是否在代理侧排查。
- 详情：`ProjectInfo/sessions/2026-1212-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261212T0740-scheduled/batch-report.json`。

## 1240 收集链系统性修复：探针输出截断、阶段误标、清理范围（2026-12-11 · 决策：無涘「系统性修复」｜记录：DSH）

- **根因**：`automation/browser/nblm-studio-list.cjs` 打印卡片 JSON 后立即 `process.exit()`，管道写入未完成即被丢弃；工作本到 744 卡时该 JSON 65,760 字节，超过 64 KiB，管道只收到 65,536 字节截断串而脚本仍以 0 退出。重定向到文件得到完整 65,760 字节，是定位根因的对照。同类写法在 19 个探针里共 118 处。
- **改动**：新增 `automation/browser/lib/exit.cjs`（`exitNow` 等 `writableLength` 归零再退出），19 个探针的 118 处退出全部改走它；`run-notebooklm-item.py` 让 claim 前的读卡在 `studio-read` 阶段执行、`run()` 对非完整 UTF-8 抛带阶段名的错误、claim 前的对话阻断返回运行级 3；`run-notebooklm-batch.sh` 按 `ITEM_BLOCKED_*` 标记报实际阻塞点；`prune-delivered-notebooklm.py` 把本批次条目目录纳入清理范围（从批次目录的 `*.log` 读 `dir=`，删除证据仍是远端 blob 一致）。
- **验证**：`scripts/test_notebooklm_automation.py` 14 项、`node --test tests/automation/browser-exit.test.mjs` 4 项全过（后者含大于 64 KiB 的真实管道写入；换回 `process.exit()` 时只剩 65,536 字节且无法解析）。真机同一条管道读取得 66,144 字节、751 卡、JSON 可解析。端到端跑 `run-notebooklm-batch.sh 1`：`youtube-idGHSezExTs` 走完 claim→总结→三资产→导图层级 4 折叠 0→`ready`→（推送首轮断线，只重推交付后远端一致）。
- 今日合计 claim 4/20：**ready 3（全部远端一致）、failed 1**；视频 3 ready、17 failed；清理 21 份已验证副本 / 191,004,672 字节（回执 `retention-20261211T115645503452.json`、`retention-20261211T123738435055.json`）。
- 仍未做：16 条视频材料要先把来源导回工作本（会让 751 卡 / 210 来源的本更重，待本人定）；视频注册器把「来源缺失」记成 generation 失败是否加 `skipped` 类目待定；`nblm-capture-deck.cjs` 连续两次返回 1（回退到下载控件成功）未查；`youtube-1ZbqYXyW74s` 与 17 条视频是否重试需授权。
- 详情：`ProjectInfo/sessions/2026-1211-pipeline-fix.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261211T0740-scheduled/batch-report.json`。上一条 0955 记录里的「17 个 claim 未用」「清理 0 项」「读卡截断」由本条更新。 修复提交 `501e751` 已推 `origin/main`，部署 run 48715343360 **success**（Pages sha 与提交一致），线上首页与 `/resources/` 均 HTTP 200。

## 0955 收集端：图文 2+1、视频 3+17；744 卡撑爆前端读取（2026-12-11 · 决策：無涘长期授权｜记录：DSH）

- 预检 `ready_to_claim`（候选 2454、返回 20、`remaining_today=20`）。开工前 headed 只读就绪检查通过（面板 true、创建控件 9、卡片 738、对话与演示文稿可用），未消耗 claim。
- **只跑完 3 条就停**：ready 2、failed 1，剩 17 个 claim 没用；停止原因是共享探针输出被截断，不是候选耗尽。
- 2 份 ready 的三项资产齐全，思维导图都有查看器「全部展开」证据（层级 3、折叠 0）；两份都推到 AI-Life-Mentor `origin/main`，本地与远端 blob 一致。第 1 份的推送首轮失败，只补推了这一步（3 次尝试后成功），没有重新调用 NotebookLM。
- `youtube-1ZbqYXyW74s` 记 `generation` 失败：三项资产其实已在 Studio 生成（截图中可见），但读不到卡片列表，所以不能当作本条结果导出。
- **阻塞根因**：`automation/browser/nblm-studio-list.cjs` 打印卡片 JSON 后立即 `process.exit()`；卡片涨到 744 条、输出 65,760 字节后超过 64 KiB 管道缓冲，管道读到的仍是 65,536 字节的截断串，脚本却以 0 退出，Python 侧报 `'utf-8' codec can't decode bytes in position 65534-65535`。同一条命令重定向到文件时是完整的 65,760 字节、JSON 可解析（已实测）。
- 未改共享管线：按 AUTOMATION-RULES §5，改管线要本人明确批准；本轮停在阻塞点并留证。
- 视频阶段：3 ready（64.3–78.6 s）、17 failed。其中 16 条是工作本里没有同名来源，1 条 25 分钟未出卡。Learn API 回读 3 条全部 `ready` 且有 `stream_url`。开工前界面用量 6%（重置 8:38 AM）、每周 0%（Dec 18 7:38 AM）。
- 清理：`prune-delivered-notebooklm.py --apply` 0 项、无 issues；本轮 6 份图床上传副本仍在 `runs/` 的条目目录里——工具只扫描传入的批次目录本身，这是既有口径，不等于远端核对失败。
- 待本人定：是否批准修 `nblm-studio-list.cjs` 的输出 flush（一行改动）；本轮 1 条失败资源、17 条失败视频是否重试；16 条来源缺失的视频材料要不要把来源导回工作本。
- 已推送 `c1f227a`，部署工作流 run 48694373488 **success**（Pages 部署 sha 与提交一致）；线上首页 HTTP 200、`/resources/` HTTP 200（13.8 MB）。
- 详情：`ProjectInfo/sessions/2026-1211-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261211T0740-scheduled/batch-report.json`；清理回执 `retention-20261211T095549931383.json`。

## 1830 收集端：图文 17+3、视频 18（2026-12-10 · 决策：無涘长期授权｜记录：DSH）

- claim 20/20：**ready 17、failed 3**；17 份都推到 AI-Life-Mentor `origin/main` 且本地/远端 blob 逐条一致；17 份思维导图都有「全部展开」层级 3、折叠 0 的证据。
- 视频 **18 条 ready、2 失败**（56.5–76.8 s），Learn API 回读全部 `ready` 且有 `stream_url`；开工前界面用量 9%（重置 5:38 PM）、每周 14%，无配额阻断。
- 三条失败：`zHtEFNtrpt8` 演示文稿卡 2700 s 未出现（`generation`）；`e7p4GPqpf18` 导图导出脚本返回 1（`export`）；`F_3kTjcYwKw` 来源隔离失败（`isolate-source`）。均留痕、未自动重试。
- 网络故障：github 多次断开，5 份 ready 的推送首轮失败，只重跑推送后全部回读一致；**另有一处越界**——手工 `git push` 把另一会话的提交 `5eb1bbca` 一并推到 AI-Life-Mentor 远端，已在会话记录写明。
- 两条视频失败（`m5KJSAj4afg`、`VhXNStjri9Q`）：提交后 Studio 出现「未能生成视频概览」错误卡，25 分钟未出成片。
- 清理 0 项：`prune` 跑通但图床 `IMGStorage` 的 `ls-remote` 超时，全部媒体副本保留（回执 `retention-20261210T184236520533.json`）。
- 已推送 `2b4a795`，部署工作流 run 48527429876 **success**，线上首页 HTTP 200、`/resources/` HTTP 200。
- 待本人定：3 条图文是否重试；2 条视频是否重做；清理核对何时补跑。
- 详情：`ProjectInfo/sessions/2026-1210-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261210T0740-scheduled/batch-report.json`。

## 1910 收集端：图文 18+2、视频 20（2026-12-09 · 决策：無涘长期授权｜记录：DSH）

- claim 20/20：**ready 18、failed 2**；18 份都推到 AI-Life-Mentor `origin/main` 且本地/远端 blob 逐条一致；18 份思维导图都有「全部展开」层级 3、折叠 0 的证据。
- 视频 **20 条 ready、0 失败**（64.1–82.1 s），Learn API 回读全部 `ready` 且有 `stream_url`；开工前界面用量 17%（重置 4:38 PM）、每周 11%，未遇配额阻断。
- 两条失败：`kGvqlLlZUis` 信息图卡片 2700 s 未出现（`generation`）；`dKS2kaI3aXE` 思维导图导出脚本返回 1（`export`）。均已留痕，未自动重试。
- 运行故障一处并已处置：手工预启动的浏览器漏带 `LAG_BROWSER_TTL_SECONDS`，默认 3600 s 在 08:42 自关，第 4 条读到 `fetch failed`；按 headed + LocalNetworkAccessChecks + TTL 43200 s 重开后恢复。隐患：批量脚本自己不设 TTL 时，外部预启动的浏览器会在 60 分钟后自关。
- 清理 0 项（回执 `retention-20261209T191118832832.json`）；浏览器与驱动进程已收。
- 待本人定：2 条 failed 是否重试；浏览器 TTL 是否写进 `run-notebooklm-batch.sh`。
- 详情：`ProjectInfo/sessions/2026-1209-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261209T0740-scheduled/batch-report.json`。

## 2105 收集端：图文 14+4、视频 17（2026-12-08 · 决策：無涘｜记录：DSH）

- claim 20/20 用尽（18 条 ledger 条目 + 2 次 retry 尝试）：**ready 14、failed 4**；14 份都推到 AI-Life-Mentor `origin/main` 且 blob 逐条一致；ledger 336 ready / 179 failed。
- 视频 17 条 ready（64.3–105.6 s，Learn 回读全部 ready 且有 `stream_url`），3 条 failed（1 来源不在本、2 成片 25 分钟未出现）；12-06 遗留 `export_pending` 成片补完。
- 两个新故障已定位：①NotebookLM 把 deck 卡图标文字从 `tablet` 改成 `slides`，等待逻辑认不出，第 1 条白等 45 分钟（已加 `ICON_ALIASES` 两行兼容，属管线改动，已报备）；②浏览器两次崩溃（CDP `fetch failed`）+ 两次 Studio 面板 `panel:false`，改成每条完成后重开浏览器才稳。
- 授权补做：第 1、3 条经 `retry` + `finish-notebooklm-item.py` 只补导出发布，未重新生成。
- LAG 主分支已推送 `9b3a0be..b406bab`（快进，`npm test` 267 项、自动化测试 11 项通过）；無涘 同日把该推送改为长期授权，流程写进共享技能。部署三次失败都在同一条布局断言（CI 量到 64.42 / 67.42 / 19，本机 8）：改为一次布局快照读取并量设计间距（0.5rem，边界 24px），推 `8487b28` 后部署工作流 **success**（171 项 e2e 通过、2 workers），线上首页与 `/careers/` 均 HTTP 200。
- 待本人定：4 条 failed 是否重试（2 条需重导来源）。
- 详情：`ProjectInfo/sessions/2026-1208-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261208T0740-scheduled/batch-report.json`；清理回执 `retention-20261208T210329856358.json`（0 项）。

## 1630 收集端：图文 18+2、视频 13（2026-12-05 · 决策：無涘｜记录：DSH）

- claim 20/20：**ready 18，18 份都推到 AI-Life-Mentor `origin/main` 且本地/远端 blob 逐条一致**；failed 2（都是 `isolate-source`）。
- 视频：今日 18 份交付资料里 **13 条 ready**（60.3–80.7 s，Learn API 回读有 `stream_url`），5 条被面板失效挡住。
- 三条真因：①开工前来源面板 0 条选中 → 八块创建瓦片全禁用（勾一条即恢复，deck 探针只报「对话没打开」）；②导入后来源卡还停在 URL 占位标题，隔离脚本只认 video_id 与目录标题，匹配 0 条即失败；③工作本跑完 20 条后 Studio 渲染 0 瓦片，视频驱动把 4 条记成 `dialog failed`、1 条停在 generating。
- 本场操作失误：分段脚本没有「同因连续失败就停」，13 条之后继续跑了 37 条补库候选，全因工作本没有同名来源记成 failed；16:16 已手工停掉。这些记录真实但会挡住后续自动选片。
- 待本人定：2 条图文是否重试（需先让隔离接受 URL 占位名）；5 条视频是否重做；37 条补库记录怎么处理；两处看门狗是否修；LAG 主分支是否推送。
- 详情：`ProjectInfo/sessions/2026-1205-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261205T0740-scheduled/batch-report.json`。

## 1135 收集端：图文 5+15、视频 3（2026-12-04 · 决策：無涘｜记录：DSH）

- claim 20/20：**ready 5，五条都推到 AI-Life-Mentor `origin/main` 并回读 blob**；failed 15。
- 主因：工作本出现同一标题的两张来源卡，`nblm-isolate-source.cjs` 按 `aria-label` 定位，反复切换同一张，隔离卡死并累积选中（最多 11 条）→ 09:29 起连续 12 条失败；另 1 条导图导出超时、1 条执行者主动停批次。已按索引清空 11 条选中，未删重复来源、未改脚本。
- 视频 3 条 ready（59.5–70.0 s，全部回读 `status=ready`）；`UGFDxbO16is` 成片卡 25 分钟未出现、`AdCgi9E90jw` 隔离失败。`61YNkTv3xgM` 空转 16 次。
- 待本人定：15 条失败是否重试；重复来源是否删一份；是否修隔离脚本；2 条视频是否重做；LAG 主分支推送仍需具体授权。
- 详情：`ProjectInfo/sessions/2026-1204-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261204T074039-scheduled/batch-report.json`。

## 2025 收集链系统性修复（2026-12-04 · 决策：無涘「系统性修复」｜记录：DSH）

- `2757ace`：隔离适配器改按位置寻址并核对 label（同名来源卡不再来回切换）+ 失败时清理选中态 + `--dry-run`；视频驱动把 `fail` 记录改成不会抛（今天就是它在 catch 里二次抛出整死驱动）+ 同候选不推进 3 次即停；资源驱动同阶段连败 3 次即停（回放今天日志：少烧 11 个 claim）。
- `automation/browser/nblm-set-sources.cjs` 同类修复已写入工作区但未提交：与 2026-11-28 的未提交守卫相邻，`trace-stage-own.py` 判为无法自动分开；待那条改动归属明确后一并提交。
- 实测均未消耗 claim：真实工作本上复现「4 条选中含重复卡 → 4 次点击收敛」，失败路径 `CLEANUP: cleared 1 | still checked 0`。
- 仍未做：重复来源卡未删；15 条失败资源未重试；2 条视频未重做；LAG 主分支未推送。

## 1600 收集端：图文 19+1、视频 19（2026-12-03 · 决策：無涘｜记录：DSH）

- claim 20/20：**ready 19，远端 blob 全部核对一致**；failed 1（`LqC0TfPmgbA` 上传后回读 SSL EOF，四项资产已生成）。
- 视频 19 条 ready（Learn API 回读有 stream）；20 次循环里另 1 次是历史候选 `61YNkTv3xgM` 重试（工作本缺其来源），候选耗尽后结束，配额未阻断。
- 按调度要求 headed 启动，`LAG_CDP_PORT=9223` 与 `LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"` 已显式带上；每 6 条重开浏览器，08:50、10:06、11:22 三次均在 7 秒内恢复。
- 待本人定：`LqC0TfPmgbA` 是否用 `finish-notebooklm-item.py` 只补上传（不重新生成）；`61YNkTv3xgM` 来源如何处理；LAG 主分支推送仍需具体授权。
- 详情：`ProjectInfo/sessions/2026-1203-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261203T074014-scheduled/batch-report.json`。

## 1505 收集端：图文 17+3、视频 17（2026-12-02 · 决策：無涘｜记录：DSH）

- claim 20/20：**ready 17，远端 blob 全部核对一致**；failed 3（上传回读 1、来源隔离 1、摘要问答数 1）。
- 视频 17 条 ready（Learn API 回读有 stream）；另 3 次是历史候选 `61YNkTv3xgM` 重试（工作本无来源），配额未阻断。
- 按调度要求 headed 启动，`LAG_CDP_PORT=9223` 与 `LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"` 已显式带上；每 6 条重开浏览器，08:47、09:58、11:01 三次全恢复。
- 待本人定：3 条失败是否重试；`61YNkTv3xgM` 来源如何处理；LAG 主分支推送仍需具体授权。
- 详情：`ProjectInfo/sessions/2026-1202-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261202T0740-scheduled/batch-report.json`；清理回执 `retention-20261202T150502711934.json`（0 项，交付走临时工作树）。

## 1532 收集端：图文 15+5、视频 15（2026-12-01 · 决策：無涘｜记录：DSH）

- claim 20/20：**ready 15，远端 blob 全部核对一致**；failed 5（上传回读 2、演示文稿超时 1、信息图导出超时 1、来源隔离 1）。
- 视频 15 条 ready（Learn API 回读有 stream）；另 5 次是历史候选 `61YNkTv3xgM` 重试（工作本无来源），配额未阻断。
- 按调度要求 headed 启动，`LAG_CDP_PORT=9223` 与 `LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"` 已显式带上；每 6 条重开浏览器，08:50、10:46、11:59 三次全恢复。
- 待本人定：5 条失败是否重试；`61YNkTv3xgM` 来源如何处理；LAG 主分支推送仍需具体授权。
- 详情：`ProjectInfo/sessions/2026-1201-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261201T0740-scheduled/batch-report.json`；清理回执 `retention-20261201T153201821536.json`（0 项，交付走临时工作树）。

## 1214 收集端：图文 17+3、视频 17（2026-11-30 · 决策：無涘｜记录：DSH）

- claim 20/20：**ready 17，远端 blob 全部核对一致**；failed 3。视频 17 条 ready（Learn API 回读有 stream）；同一候选缺来源被重试 3 次后到循环上限，配额未阻断。
- 失败：`5NEqqz5eq_w` 导图只有 2 级（合同要 ≥3）；`6bOfLEVy5Qo` 信息图卡片自报生成失败；`MYZ-Agw4d1A` 演示文稿 2700 秒无有效卡。
- **开工三处环境问题**：`node_modules` 整缺（`npm ci` 装回 301 包）；驱动起到 9223 而 item runner 回落 9222 导致首条读不到面板（须 `export LAG_CDP_PORT=9223`）；AI-Life-Mentor 他人暂存改动挡住交付（快照后临时取消暂存，16:23 对方已提交，索引干净）。
- 待本人定：3 条失败是否重试；`61YNkTv3xgM` 视频要把来源导回当前本；LAG 主分支推送仍需具体授权。
- 详情：`ProjectInfo/sessions/2026-1130-collect-resources.md`；报告 `~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261130T0740-scheduled/batch-report.json`；清理回执 `retention-20261130T170453859398.json`（0 项，交付走临时工作树）。

## 0844 收集端：1 条 ready 交付，身份异常连发两次停批，prune 清理 7 项（2026-11-12 · DSH headed）

- 本地 main 比 origin 多 1 个未推送提交 `4ee4d5d`（prune 工具），本轮一并推送。唯一 preflight `ready_to_claim`（2454 候选、选 10、当日 0/10、首项承接 `da2MK5qPRRg`）；远程去重 0 命中；标题碰撞前置检查 0 高风险（开跑 66 来源 + 新增来源后复算）。
- 评估 4 项（claim 4）：ready 并远端 blob 验证 1 —— `da2MK5qPRRg`（`59a0978b`，导图深度 3/折叠 0/50 节点）；失败 3 —— `BWPpAccQt3k`（导图深度 2 < 3 硬门槛）、`L10d3953FnU`（来源身份误配：匹配到本批新增的 GDCA Host 来源而非 IGF Host）、`OvT0lpaQhsk`（卡片身份误配：匹配到第 2 条同名旧信息图卡）。
- 停止原因 `identity-systematic`（同批连续两次身份异常；停批时演示文稿额度仍可用）：attempted 4 / **ready 1 / remote_delivered 1** / failed 3 / skipped 6；今日 claim 4/10、剩余 6。远端 main 验证时 `d95b0a55`。
- 视频阶段：策略开启、`next` 选中 `shXiIlgJnec`，begin 成功；隔离唯一来源、简洁版 9:16 + 中文简体后「立即生成」，约 10 分钟产出新卡「动画师如何在第一人称里演戏」1:07、1 个来源（viewer video duration 67.57s）；但「下载」2 分钟未落盘、无 `.crdownload`，页面资产路径不可用 → 未取得 mp4，登记 `failed`(export)，未注册、未重做。
- 收尾清理（按技能新要求）：`prune-delivered-notebooklm.py --batch-dir <本轮> --apply` → removed 7（artifact 6 + publisher-clone 1）、634,576,896 B、issues 空；回执 `~/.local/state/learn-about-games/notebooklm-daily/retention-20261112T083612443566.json`。失败/未交付文件与报告、账本、浏览器资料保留。
- 未重试既有 failed；未写 PKM / Issue marker，未触发 Daily Check-in，未发布网站，未改生产代码。无 429、无 HTTP 500。费用计量不可见。浏览器用后已关。
- 证据：`runs/batch-20261112T0740-scheduled/{batch-report.json,preflight.json,browser-workbench-state.json,deck-probe.json,source-titles.json,source-titles-now.json,video-cards-before.json}` 与 `item-01`~`item-04` 报告；摘要 `sessions/2026-1112-notebooklm-daily.md`。
- 下一步：优先修 `source_identity_ok`（video_id 硬校验）与卡片身份等待（同标题多卡去歧义）；未处理 6 项 `h2iKIVRLv3U`、`y7DSWCnGInA`、`chY8bfGa5rU`、`TO23gOGZkcA`、`SXQT4J110Dg`、`WDK4FBm3DDY`；视频导出路径需排查下载控件不落盘问题。

## 0834 收集端：3 条 ready 已远端交付，1 条演示文稿限流，视频阶段生成失败（2026-11-11 · DSH headed）

- 本地 main 与 origin 同 `e2b5590`，无暂存；`source_identity_ok` 仍为标题式匹配（11-10 的问题未修）。唯一 preflight `ready_to_claim`（2454 候选、选 10、当日 0/10、首项承接 `2E1sH-tg_to`）；远程去重 0 命中；新增标题相似度前置检查：62 个来源 vs 10 候选，最高 0.51、0 高风险。
- 评估 4 项（claim 4）：ready 并远端 blob 验证 3 —— `2E1sH-tg_to`（`ca75ad89`，push 被拒后仅重跑交付）、`P0iluGzYGpY`（`a920ec78`）、`shXiIlgJnec`（`6b1089a2`），导图深度均 3、折叠 0；`wnKI3BsSmUE` claim 后信息图已提交、演示文稿中途限流，记 failed 并停批。
- 停止原因 `quota_block(deck)`：attempted 4 / **ready 3 / remote_delivered 3** / failed 1 / skipped 6；今日 claim 4/10、剩余 6。远端 main 验证时 `e44c2da4`。
- 视频阶段：策略开启、next 返回 `ready_to_generate`；`begin` 成功，完成来源隔离（唯一候选来源）、确认简洁版 9:16 + 中文简体 + 1 来源后点「立即生成」；约 9 分钟无新视频卡片（Studio 仍 172），现存匹配卡片为 14 小时前旧产物，不冒充结果，按零自动重做登记 `failed`（stage=generation），未取得 mp4。
- 未重试既有 failed；未写 PKM / Issue marker，未触发 Daily Check-in，未发布网站，未改生产代码、未上传公开图床。无 429、无 HTTP 500。费用计量不可见。浏览器用后已关。
- 证据：`runs/batch-20261111T0740-scheduled/{batch-report.json,preflight.json,browser-workbench-state.json,deck-probe.json,source-titles.json}` 与 `item-01` 至 `item-04` 报告；摘要 `sessions/2026-1111-notebooklm-daily.md`。
- 下一步：deck 额度恢复后处理未 claim 6 项（`da2MK5qPRRg`、`BWPpAccQt3k`、`L10d3953FnU`、`OvT0lpaQhsk`、`h2iKIVRLv3U`、`y7DSWCnGInA`）；视频阶段需单独排查“立即生成后无新卡片”，并复核 11-10 的 `source_identity_ok` 修复需求。

## 0841 收集端：3 条 ready 已远端交付，来源身份误配连发两次后停批（2026-11-10 · DSH headed）

- 本地 main 与 origin 同 `feaca7c`，无暂存（含 Codex 新增的可选视频阶段接线）。唯一 preflight `ready_to_claim`（2454 候选、选 10、当日 0/10、首项承接 `WkW3FicsKUU`）；10 个 ID 远程去重 0 命中；claim 前通道全通（来源 59、Studio 9 控件、chat 可写、deck 可立即生成；PicGo 存活；干净发布克隆 `d2dc853`）。
- 评估 5 项（claim 5）：ready 并远端 blob 验证 3 —— `WkW3FicsKUU`（`4c55c099`）、`6GiLZ2YoHSc`（`873fa263`）、`3wNHW50J0UI`（`4d490ec4`），导图深度均 3、折叠 0。
- **新阻断（同签名两次）**：`jbZ3ntEvs4Y` 与 `hku42qk-0FI` 均被 `source_identity_ok` 误匹配到标题近似但 video_id 不同的既有来源（Ceremony 被当成 Winners Montage），import reused=true、隔离后仍指向旧来源。前者在生成前、后者在导出前停止，均手工记 `failed`（阶段 source-identity，含原因）；后者的 3 张工件留在 Notebook 未发布。判定为系统性来源身份缺陷，停批。
- 次要阻断：停批后复核 deck probe 亦返回「此内容将在几小时后生成」。停止原因 `source-identity-systematic`。attempted 5 / **ready 3 / remote_delivered 3** / failed 2 / skipped 5；今日 claim 5/10、剩余 5。远端 main 验证时 `b2075d47`。
- 可选视频阶段：`learning/plan.json` 的 `media_policy.video.enabled=true`；`PWE-Harness/scripts/learning-video.mjs next` 返回 `daily_limit_reached`（limit 1），按合同未领取、未生成、未重做，不影响基本批次。
- 未重试既有 failed；未写 PKM / Issue marker，未触发 Daily Check-in，未发布网站，未改生产代码。无 429、无 HTTP 500。费用计量不可见。浏览器用后已关。
- 证据：`runs/batch-20261110T0740-scheduled/{batch-report.json,preflight.json,browser-workbench-state.json,deck-probe.json}` 与 `item-01` 至 `item-05` 报告；摘要 `sessions/2026-1110-notebooklm-daily.md`。
- 下一步：授权排查 `source_identity_ok` 对“同名系列不同 video_id”的判定并回归（建议以 video_id 硬校验为主）；修好前不建议继续处理标题近似的系列候选。未处理 5 项：`2E1sH-tg_to`、`P0iluGzYGpY`、`shXiIlgJnec`、`wnKI3BsSmUE`、`da2MK5qPRRg`。

## 0842 收集端：2 条 ready 已远端交付，2 条失败，演示文稿中途限流停批（2026-11-09 · DSH headed）

- 本地 main 与 origin 同 `7a10d08`，无暂存。唯一 preflight `ready_to_claim`（2454 候选、选 10、当日 0/10、首项承接 `cY7JAkOayQM`）；10 个 ID 远程去重 0 命中。claim 前通道全通（来源 55、Studio 9 控件、chat 可写、演示文稿可立即生成；PicGo 存活；干净发布克隆 `cd47c4d`）。
- 评估 4 项（claim 4）：ready 并远端 blob 验证 2 —— `s30pjYV8aBM`（`a6276b19`）、`D9glo1vLS-I`（`beba51a0`），导图深度均 3、折叠 0。
- 失败 2：`cY7JAkOayQM`（generation：信息图卡片等待 900s 未识别，两次强制刷新后 cards=131；只读检查显示 Studio 中该候选 3 张新卡片确实存在且图标合规，属卡片身份等待环节失败，非内容缺失）；`RspwD7uVRDE`（claim 后信息图/导图已提交，演示文稿中途被限流“几小时后生成”）。
- 停止原因 `quota_block(deck)`（RspwD7uVRDE 生成中途触发）：attempted 4 / **ready 2 / remote_delivered 2** / failed 2 / skipped 6；今日 claim 4/10、剩余 6。远端 main 验证时 `abe69573`。
- 未重试既有 failed；未写 PKM / Issue marker，未触发 Daily Check-in，未发布网站，未改生产代码。无 429、无 HTTP 500。费用计量不可见。浏览器用后已关。
- 证据：`runs/batch-20261109T0740-scheduled/{batch-report.json,preflight.json,browser-workbench-state.json,deck-probe.json}` 与 `item-01` 至 `item-04` 报告；摘要 `sessions/2026-1109-notebooklm-daily.md`。
- 下一步：演示文稿限额恢复后另开批次（未处理 6 项：`WkW3FicsKUU`、`6GiLZ2YoHSc`、`3wNHW50J0UI`、`jbZ3ntEvs4Y`、`hku42qk-0FI`、`2E1sH-tg_to`）；两条 failed 不自动 retry。若 `cY7JAkOayQM` 类卡片等待失败再次出现，需授权排查卡片等待/基线逻辑。

## 0830 收集端：3 条 ready 全部远端交付、零失败，演示文稿配额停批（2026-11-08 · DSH headed）

- 本地 main 与 origin 同 `cf4c04e`，无暂存。唯一 preflight `ready_to_claim`（2454 候选、选 10、当日 0/10、首项承接 `Xpfm_xtKZdc`）；10 个 ID 远程去重 0 命中。
- claim 前通道全通：headed 长期本 `available`（来源 52、Studio 9 控件、chat 可写、演示文稿可立即生成）、PicGo 存活、AI-Life-Mentor main 干净、干净发布克隆 `db9bb8e`。
- 评估 4 项（claim 3）：**3 条全部 ready 并远端 blob 验证** —— `Xpfm_xtKZdc`（`0d81cdbe`）、`2RPdqg5fiz8`（`eaaae0ea`）、`n0bFSdch8rk`（`de4751c8`，导图深度 4），折叠均为 0；`cY7JAkOayQM` 在 claim 前遇演示文稿“几小时后生成”，未耗 claim。本批 failed 0。
- 停止原因 `quota_block(deck)`（08:29，与前一日 08:29 相近，符合滚动窗口内额度被连续批次消耗）：attempted 4 / **ready 3 / remote_delivered 3** / failed 0 / skipped 6；今日 claim 3/10、剩余 7。远端 main 验证时 `f417b185`。
- 未重试既有 failed；未写 PKM / Issue marker，未触发 Daily Check-in，未发布网站，未改生产代码。无 429、无 HTTP 500。费用计量不可见。浏览器用后已关。
- 证据：`runs/batch-20261108T0740-scheduled/{batch-report.json,preflight.json,browser-workbench-state.json,deck-probe.json}` 与 `item-01` 至 `item-04` 报告；摘要 `sessions/2026-1108-notebooklm-daily.md`。
- 下一步：演示文稿限额恢复后另开批次（未处理 6 项：`s30pjYV8aBM`、`D9glo1vLS-I`、`RspwD7uVRDE`、`WkW3FicsKUU`、`6GiLZ2YoHSc`、`3wNHW50J0UI`）。

## 0830 收集端：3 条 ready 全部远端交付、零失败，演示文稿配额停批（2026-11-07 · DSH headed）

- 本地 main 与 origin 同 `62ebf36`，无暂存。唯一 preflight `ready_to_claim`（2454 候选、选 10、当日 0/10、首项承接 `2ZHOUAjzDj0`）；10 个 ID 远程去重 0 命中。
- claim 前通道全通：headed 长期本 `available`（来源 49、Studio 9 控件、chat 可写、演示文稿可立即生成）、PicGo 存活、AI-Life-Mentor main 干净、干净发布克隆 `34afec9`。
- 评估 4 项（claim 3）：**3 条全部 ready 并远端 blob 验证** —— `2ZHOUAjzDj0`（`dd328b52`）、`en2QcehKJd8`（`d6159a69`）、`yeyMASDMfB4`（`a6016c5d`），导图深度均 3、折叠 0；`Xpfm_xtKZdc` 在 claim 前遇演示文稿“几小时后生成”，未耗 claim。本批 failed 0。
- 停止原因 `quota_block(deck)`（08:29，早于此前 11:00 左右，符合滚动窗口内额度被连续批次消耗的观察）：attempted 4 / **ready 3 / remote_delivered 3** / failed 0 / skipped 6；今日 claim 3/10、剩余 7。远端 main 验证时 `edc66bb7`。
- 未重试既有 failed；未写 PKM / Issue marker，未触发 Daily Check-in，未发布网站，未改生产代码。无 429、无 HTTP 500。费用计量不可见。浏览器用后已关。
- 证据：`runs/batch-20261107T0740-scheduled/{batch-report.json,preflight.json,browser-workbench-state.json,deck-probe.json}` 与 `item-01` 至 `item-04` 报告；摘要 `sessions/2026-1107-notebooklm-daily.md`。
- 下一步：演示文稿限额恢复后另开批次（未处理 6 项：`2RPdqg5fiz8`、`n0bFSdch8rk`、`cY7JAkOayQM`、`s30pjYV8aBM`、`D9glo1vLS-I`、`RspwD7uVRDE`）。

## 1126 收集端：2 条 ready 已远端交付，1 条上传瞬时失败，演示文稿配额停批（2026-11-06 · DSH headed）

- 本地 main 与 origin 同 `7b9b0c0`，无暂存。唯一 preflight `ready_to_claim`（2454 候选、选 10、当日 0/10、首项承接 `pG4UxqRMNX0`）；10 个 ID 远程去重 0 命中。
- claim 前通道全通：headed 长期本 `available`（来源 46、Studio 9 控件、chat 可写、演示文稿可立即生成）、PicGo 存活、AI-Life-Mentor main 干净、干净发布克隆 `6a4101e`。
- 评估 4 项（claim 3）：ready 并远端 blob 验证 2 —— `oz_mTRuiIYg`（`7a311cf8`）、`yQFTFS9ZO5E`（`727bb7df`），导图深度均 3、折叠 0；claim 后失败 1 —— `pG4UxqRMNX0`（upload：信息图成功后下一条请求 HTTP 500，PicGo 底层 GitHub 400；同通道重测既有文件成功、GitHub API 200，判定瞬时失败；诊断新增 2 个未被引用的重复图片）；`2ZHOUAjzDj0` claim 前遇演示文稿“几小时后生成”，未耗 claim。
- 停止原因 `quota_block(deck)`（11:25）：attempted 4 / **ready 2 / remote_delivered 2** / failed 1 / skipped 6；今日 claim 3/10、剩余 7。远端 main 验证时 `26a311a7`。
- 未重试既有 failed；未写 PKM / Issue marker，未触发 Daily Check-in，未发布网站，未改生产代码。无 429、HTTP 500 一次（上传瞬时）。费用计量不可见。浏览器用后已关。
- 证据：`runs/batch-20261106T1024-scheduled/{batch-report.json,preflight.json,browser-workbench-state.json,deck-probe.json}` 与 `item-01` 至 `item-04` 报告；摘要 `sessions/2026-1106-notebooklm-daily.md`。
- 下一步：演示文稿限额恢复后另开批次（未处理 6 项：`en2QcehKJd8`、`yeyMASDMfB4`、`Xpfm_xtKZdc`、`2RPdqg5fiz8`、`n0bFSdch8rk`、`cY7JAkOayQM`）；`pG4UxqRMNX0` 不自动 retry。

## 1107 收集端：3 条 ready 已远端交付，1 条 summary 疑点核验失败，演示文稿配额停批（2026-11-05 · DSH headed）

- 本地 main 与 origin 同 `84c784a`；边界解析器工作区与远端一致（含 11-04 双语修复）。唯一 preflight `ready_to_claim`（2454 候选、选 10、当日 0/10、首项承接 11-04 的 `N-dPDsLTrTE`）；10 个 ID 远程去重 0 命中。
- claim 前通道全通：headed 长期本 `available`（来源 42、Studio 9 控件、chat 可写、演示文稿可立即生成）、PicGo 存活、AI-Life-Mentor main 干净、干净发布克隆 `c50059a`。
- 评估 5 项（claim 4）：ready 并远端 blob 验证 3 —— `N-dPDsLTrTE`（`939f7b64`）、`HRfl3xVL32Q`（`6271e3ec`）、`DLyW2rmVukk`（`c449fdd5`），导图深度均 3、折叠 0；claim 后失败 1 —— `UfUjrGheJvk`（summary 疑点核验：`nblm-extract-answer.cjs` 期望 ≥12 条回答、实际 11 条，probe 回答未出现）；`pG4UxqRMNX0` 在 claim 前遇演示文稿“几小时后生成”，未耗 claim。
- 停止原因 `quota_block(deck)`（11:05）：attempted 5 / **ready 3 / remote_delivered 3** / failed 1 / skipped 5；今日 claim 4/10、剩余 6。远端 main 验证时 `15c5a6f8`。
- 未重试既有 failed；未写 PKM / Issue marker，未触发 Daily Check-in，未发布网站，未改生产代码。无 429、无 HTTP 500。费用计量不可见。浏览器用后已关。
- 证据：`runs/batch-20261105T1000-scheduled/{batch-report.json,preflight.json,browser-workbench-state.json,deck-probe.json}` 与 `item-01` 至 `item-05` 报告；摘要 `sessions/2026-1105-notebooklm-daily.md`。
- 下一步：演示文稿限额恢复后另开批次（剩余 5 项顺延：`oz_mTRuiIYg`、`yQFTFS9ZO5E`、`2ZHOUAjzDj0`、`en2QcehKJd8`、`yeyMASDMfB4`）；`UfUjrGheJvk` 不自动 retry。

## 1200 收集端第二批：解析器修复生效，3 条 ready 已远端交付（2026-11-04 · DSH headed）

- 授权：無涘 11:15 明确授权的补充批次（当日剩余 8 claim、串行 1、不重试上午两条 failed、单批 ≤60 分钟）。核对 `0a9a96f` 已在 HEAD 与 origin，工作区脚本与远端一致；首条 summary 即切分成功，证明修复生效，ledger 未追溯改写。
- 实时 preflight `ready_to_claim`（8 项；当日已 claim 2、剩余 8），与授权参考顺序一致；远程去重 0 命中。claim 前通道全通：headed 长期本 `available`（来源 39、Studio 9 控件、chat 可写、演示文稿可立即生成）、PicGo 存活、AI-Life-Mentor main 干净且 fetch 正常、干净发布克隆 `d58f2325`。
- 串行完成 3 条并远端 blob 回读验证：`YoOCUpdYYm4`（`0bc026fe`）、`vyafiQG6XEU`（`faac94c1`；首次 push 被拒后仅重跑交付脚本，未重调 NotebookLM）、`W9R132PueC4`（`6da98e44`）；导图深度均 3、折叠 0。远端 main 验证时 `ba99ecf8`。
- 达 50 分钟（预算 60）停批：attempted 3 / **ready 3 / remote_delivered 3** / failed 0 / skipped 5；今日 claim 5/10、剩余 5；停止原因 `batch-time-budget-60m`。未 claim：`N-dPDsLTrTE`、`UfUjrGheJvk`、`HRfl3xVL32Q`、`DLyW2rmVukk`、`pG4UxqRMNX0`。
- 未重试上午两条 failed；未写 PKM / Issue marker，未触发 Daily Check-in，未发布网站，未扩量、未改生产代码。无 429、无 HTTP 500。费用计量不可见。浏览器用后已关。
- 证据：`runs/batch-20261104T1110-second/{batch-report.json,preflight.json,browser-workbench-state.json,deck-probe.json}` 与 `item-01` 至 `item-03` 报告；本批摘要 `sessions/2026-1104-notebooklm-daily-second-batch.md`。

## 1012 收集端：回答缺边界标记，summary 格式系统性阻断，ready 0（2026-11-04 · DSH headed）

- 单次 preflight `ready_to_claim`（2454 个目录候选，按序取 10；当日初始 claim 0/10）。headed 复用隔离画像打开长期本；首 claim 前确认来源面板 37 项、Studio 控件 9 个、chat 编辑框可写、演示文稿可立即生成。
- 评估 2 项（claim 2/10，剩余 8）：`MdmY9Mt-vz8`（`run-20261104100158-96345`）与 `NPGZRcXvuso`（`run-20261104100607-98211`）均在 summary 阶段失败，签名相同——NotebookLM 回答含“来源边界”字样但非精确 `来源边界：` 内联标记、也非独立标题行，`notebooklm-split-answer.py` 按设计拒绝猜测切分。两条已记 ledger `failed`，不自动重试。
- 判定为系统性阻断（不同候选连续复现），为保全剩余 8 个 claim 停批：attempted 2 / **ready 0 / remote_delivered 0** / failed 2 / skipped 8，停止原因 `summary-format-systematic`。
- 未生成上线资产、未上传、未写 ready JSON 或交付；未写 PKM / Issue marker，未触发 Daily Check-in，未发布网站，未改生产代码。无 429、无 HTTP 500。费用计量不可见。浏览器用后已关。
- 证据：`runs/batch-20261104T1000-scheduled/{batch-report.json,preflight.json,browser-workbench-state.json,deck-probe.json}` 与 `item-01`、`item-02` 报告；回答原文仅本机。下一步需明确授权修 `automation/notebooklm-split-answer.py` 边界识别并回归，再另开批次；余下 8 项顺延。

## 1115 收集端：4 条 ready 已远端交付，1 条上传失败，演示文稿配额停批（2026-11-03 · DSH headed）

- 单次 preflight `ready_to_claim`（2454 个目录候选，按顺序选取 10；当日初始 claim 0/10）。复用隔离画像以 headed Chrome 打开既有长期本；首 claim 前确认来源面板 32 项、Studio 控件 9 个、chat panel 编辑框可写、演示文稿可立即生成。
- 依序评估 6 项：实际 claim 5（5/10，剩余 5）；ready 并远端 blob 回读确认 4（`dSe7eg8Dj98`、`QgmIs32SWdM`、`3SAdUHgaF9w`、`uUtQb81UMlw`，导图深度 3–4、折叠 0）；claimed 后失败 1（`mHc2iCfDoro` upload HTTP 500，PicGo 日志为到 GitHub 的 TLS 建链前断开，瞬时网络故障）；`MdmY9Mt-vz8` 在 claim 前遇演示文稿“几小时后生成”限额，未耗 claim，记 `quota_block(deck)` 并停批。后 4 项未 claim。
- 四条远端 inbox 文件：`2026-1103-1016-design-fundamentals.json`（`59d0fc7b`）、`2026-1103-1045-systems-mechanics.json`（`d3fbe4e5`）、`2026-1103-1058-playtesting.json`（`3fa9a5ba`）、`2026-1103-1114-game-feel-feedback.json`（`1553af9a`）；远端 main 验证时 `be4e745e`。隔离发布克隆只提交本批 JSON，AI-Life-Mentor 原工作树未动。
- 无 429；未重试 failed 候选。实际费用计量不可见，未购买或升级服务。未写 PKM / Issue marker，未触发 Daily Check-in，未发布网站。停止原因 `quota_block(deck)`。
- 证据：`runs/batch-20261103T1000-scheduled/{batch-report.json,preflight.json,deck-probe.json,browser-workbench-state.json}` 及 `item-01` 至 `item-06` 报告。无 NotebookLM 私有正文或工作台 URL 写入本记录。
- 下一步：演示文稿限额恢复后另开批次并重新 preflight；本批剩余 4 项顺延，`mHc2iCfDoro` 不自动 retry。

## 1103 收集端：2 条 ready 已远端交付，2 条失败，演示文稿配额停批（2026-11-02 · DSH headed）

- 单次 preflight `ready_to_claim`（2454 个目录候选，按顺序选取 10；当日初始 claim 0/10）。复用隔离画像并以 headed Chrome 打开既有长期本；首 claim 前确认来源面板 28 项、Studio 控件 9 个、chat panel 编辑框可写、演示文稿可立即生成。
- 本轮依序评估 5 项：实际 claim 4（4/10，剩余 6）；ready 并远端 blob 回读确认 2（`10YhD9HMsPA`、`OhRZWuuBN8w`）；claimed 后失败 2（`WMlEyfqVZLk` generation、`lxRgmZTEBHM` upload HTTP 500）；`dSe7eg8Dj98` 在 claim 前遇演示文稿“几小时后生成”限额，未耗 claim，记 `quota_block(deck)` 并停批。后 5 项未 claim。
- `OhRZWuuBN8w` 首次交付因 origin/main 前进而 push rejected；在隔离干净发布克隆中 fast-forward rebase 单文件提交，仅重跑交付脚本，未重跑 NotebookLM；远端路径与 blob SHA 匹配。AI-Life-Mentor 原有脏工作树未修改。两条远端 inbox 文件分别为 `2026-1102-1023-prototyping-experimentation.json`、`2026-1102-1102-narrative-expression.json`。
- 无 429；未重试 failed 候选。实际费用计量不可见，未购买或升级服务。未写 PKM / Issue marker，未触发 Daily Check-in，未发布网站。停止原因 `quota_block(deck)`。
- 证据：`runs/batch-20261102T1000-scheduled/{batch-report.json,preflight.json,delivery-retry.json}` 及对应 `item-01` 至 `item-05` 报告。无 NotebookLM 私有正文或工作台 URL 写入本记录。
- 下一步：演示文稿限额恢复后另开批次并重新 preflight；本批剩余 5 项顺延，2 条 failed 不自动 retry。

## 技能与旧接线流程精简（2026-11-01 17:42:53 +0800 · Codex）

决策：無涘（全局要求精简过度流程）｜记录：Codex。收集技能的普通小批次确认条款对齐现行全局费用规则；保留实际每日 claim 限制、串行/零自动重试默认、失败候选显式重跑授权、浏览器 readiness、来源隔离及全部产物合同。项目接线取 Director 当前模板，按工作段留痕、仅状态变化更新 Progress。未调用 NotebookLM、claim/retry、上传或改生产代码；此前浏览器阻塞状态仍以原工作段证据为准。本场完整对照在 Director/GlobalInfo/RuleChanges/20261101T173911+0800-proportionate-skill-audit/Review.md，摘要在 AI-Life-Mentor/ProjectInfo/sessions/2026-1101-proportionate-work.md。

## 1540 收集端续跑收口：导图兼容修复实机通过，chat 权限不明零 claim 停批（2026-11-01 · DSH）

- 15:05 续跑预检 `ready_to_claim`（2454 候选/选中 10）；复用 headed 隔离 Chrome 的零配额检查仍不能证明总结生成权限：chat composer disabled，且无明确配额提示，浏览器 readiness 为 `unknown`。
- `automation/browser/nblm-export-mindmap.cjs` 已兼容中英文展开/收起标签；在既有卡片实测通过（40 节点、根节点外深度 3、4 列、折叠 0、渲染稳定）。这验证修复，不代表本轮生成了新资产。
- attempted **0** / ready **0** / remote_delivered **0** / failed **0** / skipped **10**；claim **0/10**，剩余 **10**。未 claim/生成/上传/交付/写 PKM 或 Issue/触发 Daily Check-in/发布网站；停止原因 `browser-notebook-access`。无候选失败记录，历史 failed 未重试。
- 证据：`runs/batch-20261101T1505-continue/{report.json,browser-readiness.json,mindmap-compatibility.json,preflight.json}`；本工作段摘要与脱敏对话摘录见 `sessions/2026-1101-notebooklm-daily.md`、`dialogues/2026-1101.md`。收口时未找到原始 DSH transcript；事后归档定位更正见该日报末节（只验证可读及 zstd 流，不声称逐回合完整或摘要覆盖已核）。
- 下一步：只有 NotebookLM chat 的可写能力得到明确验证后，才在新运行中 fresh preflight；未获授权时不 claim/retry。现存 headed 隔离 Chrome 保留，本收口段未触碰。`automation/browser/cdp.cjs` 的既有改动与本轮获批修复无关，保留不提交。

## 1101 收集端：导图中文标签阻断，零 claim 停批（2026-11-01 · DSH headed)

- preflight `ready_to_claim`（2454 候选/选中 10，自 `10YhD9HMsPA` 起；当日 claim 0/10）。
  浏览器复用隔离画像 headed Chrome、CDP 9223：来源 28、Studio 56 卡/9 创建钮、deck 立即生成可用；
  chat composer 存在但 disabled、无明确限额提示，因此未声称聊天请求已验证可发送。
- 首 claim 前零配额复验现存导图：viewer 可打开，工具栏展开标签为 `展开所有节点`，
  `nblm-export-mindmap.cjs` 只查英文 `Expand all nodes`/`Collapse all nodes`，返回 `EXPAND: no expand button`。
  该系统性阻断本轮复现；修 runner 仍待明确授权，本轮不改代码。Studio 已恢复列表态，浏览器保持 headed。
- attempted 0（耗 claim 0）/ **ready 0 / remote_delivered 0** / failed 0 / skipped 10；
  当日 claim **0/10、剩余 10**。未 claim 候选，故无候选失败记录；历史 failed 未重跑。
  未生成、上传、发布 inbox、写 PKM/建 Issue/触发 Daily Check-in/发布网站。
- 停止原因：`export-mindmap-systematic`（BLOCKED，思维导图展开/深度证明是 ready 硬门槛；首条 claim 前停批保全额度）。
  证据 `runs/batch-20261101T1000-manual/`；日报 `sessions/2026-1101-notebooklm-daily.md`。
- 下一步待定：待無涘明确授权修复并验证中英文展开/收起标签兼容后，重新预检并处理当前候选；历史 failed 不自动 retry。


## 1030 收集端：导图中文标签未修复，零 claim 停批（2026-10-30 · muse-spark-1.3-contributor)

- preflight `ready_to_claim`（2454 候选/选中 10，自 `10YhD9HMsPA` 起；
  当日已 claim 0/10、剩余 10）。浏览器就绪 `available`：复用隔离画像 headed CDP 9223；
  长期本 `c8090f54` 可编辑（Studio 56 卡/9 创建钮、来源 28、deck 可立即生成、chat 可用，均为零配额探针）。
- 零 claim 复验证实系统性失败：既有卡片 viewer 正常打开且 SVG 存在（12 texts），toolbar 已中文化
  （`展开所有节点`；另有 放大/缩小/Download mindmap as image），runner `nblm-export-mindmap.cjs`
  L124/150-152 只查英文标签，必报 `EXPAND: no expand button`（与 10-23/24/25/26/27/28/29 同签名）。
  修 runner 未获授权，本轮不改代码。
- attempted 0（耗 claim 0）/ **ready 0 / remote_delivered 0** / failed 0 / skipped 10；
  当日 claim **0/10、剩余 10**；ledger 未动（101 ready / 94 failed，无非终态条目）。
  历史 failed 未重跑。未写 PKM/建 Issue/触发 Daily Check-in/发布网站。
- 停止原因：`export-mindmap-systematic`（BLOCKED，首 claim 前停批以保全配额）。
  浏览器未关（9223 headed 保留，viewer 已恢复列表态）。证据 `runs/batch-20261030T1002-manual/`。
  摘要 `sessions/2026-1030-notebooklm-daily.md`。
- 下一步待無涘定：① 是否授权修 runner（兼容中英文展开/收起标签＋回归验证）；
  ② 修好后历史 failed 是否新自然日 retry（各耗 1 新 claim）；③ 剩余 10 条顺延。

## 1029 收集端：导图中文标签未修复，零 claim 停批（2026-10-29 · muse-spark-1.3-contributor)

- preflight `ready_to_claim`（2454 候选/选中 10，自 `10YhD9HMsPA` 起；
  当日已 claim 0/10、剩余 10）。浏览器就绪 `available`：复用隔离画像 headed CDP 9223；
  到场零标签页，经浏览器通道重建长期本 `c8090f54` 标签，直达可编辑工作台
  （Studio 56 卡/9 创建钮、来源 28、deck 可立即生成、chat 可用，均为零配额探针）。
- 零 claim 复验证实系统性失败：既有卡片 viewer 正常打开且 SVG 存在（12 texts），toolbar 已中文化
  （`展开所有节点`；另有 放大/缩小/Download mindmap as image），runner `nblm-export-mindmap.cjs`
  L124/150-152 只查英文标签，必报 `EXPAND: no expand button`（与 10-23/24/25/26/27/28 同签名）。
  修 runner 未获授权，本轮不改代码。
- attempted 0（耗 claim 0）/ **ready 0 / remote_delivered 0** / failed 0 / skipped 10；
  当日 claim **0/10、剩余 10**；ledger 未动（101 ready / 94 failed，无非终态条目）。
  历史 failed 未重跑。未写 PKM/建 Issue/触发 Daily Check-in/发布网站。
- 停止原因：`export-mindmap-systematic`（BLOCKED，首 claim 前停批以保全配额）。
  浏览器未关（9223 headed 保留，viewer 已恢复列表态）。证据 `runs/batch-20261029T1000-manual/`。
  摘要 `sessions/2026-1029-notebooklm-daily.md`。
- 下一步待無涘定：① 是否授权修 runner（兼容中英文展开/收起标签＋回归验证）；
  ② 修好后历史 failed 是否新自然日 retry（各耗 1 新 claim）；③ 剩余 10 条顺延。

## 1028 收集端：导图中文标签未修复，零 claim 停批（2026-10-28 · muse-spark-1.3-contributor)

- preflight `ready_to_claim`（2454 候选/选中 10，自 `10YhD9HMsPA` 起；
  当日已 claim 0/10、剩余 10）。浏览器就绪 `available`：复用隔离画像 headed CDP 9223，
  长期本 `c8090f54` 可编辑（Studio 56 卡/9 创建钮、来源 28、deck 可立即生成、chat 可用，均为零配额探针）。
- 零 claim 复验证实系统性失败：既有卡片 viewer 正常打开且 target 出现，toolbar 已中文化
  （`展开所有节点`；另有 放大/缩小/Download mindmap as image），runner `nblm-export-mindmap.cjs`
  L124/150-152 只查英文标签，必报 `EXPAND: no expand button`（与 10-23/24/25/26/27 同签名）。
  修 runner 未获授权，本轮不改代码。
- attempted 0（耗 claim 0）/ **ready 0 / remote_delivered 0** / failed 0 / skipped 10；
  当日 claim **0/10、剩余 10**；ledger 未动（101 ready / 94 failed，无非终态条目）。
  历史 failed 未重跑。未写 PKM/建 Issue/触发 Daily Check-in/发布网站。
- 停止原因：`export-mindmap-systematic`（BLOCKED，首 claim 前停批以保全配额）。
  浏览器未关（9223 headed 保留，viewer 已恢复列表态）。证据 `runs/batch-20261028T1000-manual/`。
  摘要 `sessions/2026-1028-notebooklm-daily.md`。
- 下一步待無涘定：① 是否授权修 runner（兼容中英文展开/收起标签＋回归验证）；
  ② 修好后历史 failed 是否新自然日 retry（各耗 1 新 claim）；③ 剩余 10 条顺延。

## 1027 收集端：导图中文标签未修复，零 claim 停批（2026-10-27 · muse-spark-1.3-contributor)

- preflight `ready_to_claim`（2454 候选/选中 10，自 `10YhD9HMsPA` 起；
  当日已 claim 0/10、剩余 10）。浏览器就绪 `available`：复用隔离画像 headed CDP 9223，
  长期本 `c8090f54` 可编辑（Studio 56 卡/9 创建钮、来源 28、deck 可立即生成、chat 可用，均为零配额探针）。
- 零 claim 复验证实系统性失败：既有卡片 viewer 正常打开且 SVG 存在（12 texts），toolbar 已中文化
  （`展开所有节点`；另有 放大/缩小/Download mindmap as image），runner `nblm-export-mindmap.cjs`
  L124/150-152 只查英文标签，必报 `EXPAND: no expand button`（与 10-23/24/25/26 同签名）。
  修 runner 未获授权，本轮不改代码。
- attempted 0（耗 claim 0）/ **ready 0 / remote_delivered 0** / failed 0 / skipped 10；
  当日 claim **0/10、剩余 10**；ledger 未动（101 ready / 94 failed，无非终态条目）。
  历史 failed 未重跑。未写 PKM/建 Issue/触发 Daily Check-in/发布网站。
- 停止原因：`export-mindmap-systematic`（BLOCKED，首 claim 前停批以保全配额）。
  浏览器未关（9223 headed 保留，viewer 已恢复列表态）。证据 `runs/batch-20261027T1000-manual/`（state dir）。
  摘要 `sessions/2026-1027-notebooklm-daily.md`。
- 下一步待無涘定：① 是否授权修 runner（兼容中英文展开/收起标签＋回归验证）；
  ② 修好后历史 failed 是否新自然日 retry（各耗 1 新 claim）；③ 剩余 10 条顺延。

## 1026 收集端补跑：导图中文标签未修复，零 claim 停批（2026-10-26 · muse-spark-1.3-contributor)

- 补跑今早 10:00 传输中断轮。preflight `ready_to_claim`（2454 候选/选中 10，自 `10YhD9HMsPA` 起；
  当日已 claim 0/10、剩余 10）。浏览器就绪 `available`：复用隔离画像 headed CDP 9223，
  长期本 `c8090f54` 可编辑（Studio 56 卡/9 创建钮、来源 28、deck 可立即生成、chat 可用，均为零配额探针）。
- 零 claim 复现系统性失败：既有卡片 viewer 正常打开且 SVG 存在（86 text），toolbar 已中文化
  （本次 `收起所有节点`＝已展开态；另有 放大/缩小/Download mindmap as image），runner `nblm-export-mindmap.cjs`
  L124/150-152 只查英文标签，必报 `EXPAND: no expand button`（与 10-23/10-24/10-25 同签名）。
  修 runner 未获授权，本轮不改代码。
- attempted 0（耗 claim 0）/ **ready 0 / remote_delivered 0** / failed 0 / skipped 10；
  当日 claim **0/10、剩余 10**；ledger 未动（101 ready / 94 failed，无非终态条目）。
  历史 failed 未重跑。未写 PKM/建 Issue/触发 Daily Check-in/发布网站。
- 停止原因：`export-mindmap-systematic`（BLOCKED，首 claim 前停批以保全配额）。
  浏览器未关（9223 headed 保留）。证据 `runs/batch-20261026T1000-manual/`（state dir）。
  摘要 `sessions/2026-1026-notebooklm-daily.md`。
- 下一步待無涘定：① 是否授权修 runner（兼容中英文展开/收起标签＋回归验证）；
  ② 修好后历史 failed 是否新自然日 retry（各耗 1 新 claim）；③ 剩余 10 条顺延。

## 1025 收集端：导图中文标签未修复，零 claim 停批（2026-10-25 · muse-spark-1.3-contributor)

- preflight `ready_to_claim`（2454 候选/选中 10，自 `10YhD9HMsPA` 起；当日已 claim 0/10、剩余 10）。
  浏览器就绪 `available`：复用隔离画像 headed CDP 9223，长期本经卡片链进入
  `c8090f54-827f-…`（题名一致；记录 `b3d5` 后缀与卡片实际不一致，直链旧 ID 落 `找不到笔记本` toast，
  已以卡片链为准进入可编辑工作台；Studio 56 卡/9 创建钮、来源 28、deck 可立即生成、chat 可用，均为零配额探针）。
- 零 claim 复现系统性失败：既有卡片 viewer 正常打开且 SVG 存在（12 text），但 toolbar 已中文化
 （`展开所有节点`；另有 放大/缩小/Download mindmap as image），runner `nblm-export-mindmap.cjs`
  L124/150-152 只查英文标签，必报 `EXPAND: no expand button`（与 10-23/10-24 同签名）。
  修 runner 未获授权，本轮不改代码。
- attempted 0（耗 claim 0）/ **ready 0 / remote_delivered 0** / failed 0 / skipped 10；
  当日 claim **0/10、剩余 10**；ledger 未动（101 ready / 94 failed，无非终态条目）。
  历史 failed 未重跑。未写 PKM/建 Issue/触发 Daily Check-in/发布网站。
- 停止原因：`export-mindmap-systematic`（BLOCKED，首 claim 前停批以保全配额）。
  浏览器未关（9223 headed 保留）。证据 `runs/batch-20251025T1000-manual/`（state dir）。
  摘要 `sessions/2026-1025-notebooklm-daily.md`。
- 下一步待無涘定：① 是否授权修 runner（兼容中英文展开标签＋回归验证，并核对长期本 ID 后缀）；
  ② 修好后历史 failed 是否新自然日 retry（各耗 1 新 claim）；③ 剩余 10 条顺延。

## 1024 收集端：导图中文标签未修复，零 claim 停批（2026-10-24 · muse-spark-1.3-contributor)

- preflight `ready_to_claim`（2454 候选/选中 10，自 `10YhD9HMsPA` 起；当日已 claim 0/10、剩余 10）。
  浏览器就绪 `available`：复用隔离画像 headed CDP 9223，长期本 `c8090f54` 可编辑
  （Studio 56 卡/9 创建钮、来源 28、deck 可立即生成、chat 可用；均为零配额探针）。
- 零 claim 复现系统性失败：既有卡片 viewer 正常打开且 SVG 存在，但 `EXPAND: no expand button`
  （与 10-23 同签名）；只读 toolbar dump 确诊 viewer 工具栏已中文化（`展开所有节点`），
  runner `nblm-export-mindmap.cjs` 只查英文标签。修 runner 未获授权，本轮不改代码。
- attempted 0（耗 claim 0）/ **ready 0 / remote_delivered 0** / failed 0 / skipped 10；
  当日 claim **0/10、剩余 10**；ledger 未动（101 ready / 94 failed，无非终态条目）。
  历史 failed 未重跑。未写 PKM/建 Issue/触发 Daily Check-in/发布网站。
- 停止原因：`export-mindmap-systematic`（BLOCKED，首 claim 前停批以保全配额）。
  浏览器未关（9223 保留）。证据 `runs/batch-20261024T1000-manual/`（state dir）。
  摘要 `sessions/2026-1024-notebooklm-daily.md`。
- 下一步待無涘定：① 是否授权修 runner（兼容中英文展开标签＋回归验证）；
  ② 修好后历史 failed 是否新自然日 retry（各耗 1 新 claim）；③ 剩余 10 条顺延。

## 1023 收集端：3 claim 零交付，导图查看器改中文致 export 系统性失败停批（2026-10-23 · muse-spark-1.3-contributor)

- preflight `ready_to_claim`（2454 候选/选中 10，自 `jI-5nZgtWc8` 起；当日已 claim 0/10、剩余 10）。
  浏览器就绪 `available`：复用隔离画像 headed CDP 9223，到场零标签页后重建长期本
  `c8090f54` 标签，直链可编辑（Studio 47 卡/9 创建钮、来源 25、deck-immediate/chat 可用）。
- attempted 3（耗 claim 3）/ **ready 0 / remote_delivered 0** / failed 3 / skipped 7（主动停批）；
  当日 claim **3/10、剩余 7**；ledger 现 101 ready / 94 failed，无非终态条目。
- 失败（claim 已耗，不自动重跑）：`jI-5nZgtWc8` export 信息图页面资产路径未捕获 200 体
  （第二条下载路径补试成功 5.6MB PNG，但 ledger 已 failed 且无 retry 授权，仍记 failed）；
  `_ez3DAnaxTU`、`gdBACyIOCtc` export 导图 `no expand button`。
- 根因确诊：导图 viewer（OOPIF 帧）工具栏已中文化（展开=`展开所有节点`），runner
  `nblm-export-mindmap.cjs` 只查英文 aria-label，条条必败；帧内 12 文本节点内容正常。
  证据 `runs/batch-20261023T1000-manual/` 及三条 `runs/2026-10-23T10*-item-*/`。摘要
  `sessions/2026-1023-notebooklm-daily.md`。
- 停止原因：`export-mindmap-systematic`（BLOCKED，为保剩余 claim 及服务端配额停批）。
  浏览器未关（9223 保留）。PicGo 存活。本轮无 ready，无交付动作。
- 下一步待無涘定：① 是否授权修 runner（兼容中英文展开标签＋回归验证）；
  ② 修好后三条 failed 是否新自然日 retry（各耗 1 新 claim）；③ 剩余 7 条（`10YhD9HMsPA` 起）顺延。

## 1022 收集端：工作台仍失访，零 claim 停批（2026-10-22 · muse-spark-1.3-contributor)

- preflight `ready_to_claim`（2454 候选/选中 10 自 `jI-5nZgtWc8` 起，当日已 claim 0/10、剩余 10）。
- 浏览器就绪 `unavailable`：复用隔离画像 headed CDP 9223；到场零标签页，重建长期本
  `c8090f54` 标签后首载落 `accessrequest` 无权查看页（“您无权查看此笔记本”），直链重导航
  复核翻转 `location=unsupported` 营销页（与 10-19 同签名）；studio/deck/chat 零配额探针
  皆无可用页面目标。Google 会话仍在，未输凭据、未点请求权限。
- attempted 0 / **ready 0 / remote_delivered 0** / failed 0 / skipped 10（未耗 claim）；
  当日 claim **0/10、剩余 10**；ledger 现 101 ready / 91 failed，无非终态条目。
- 停止原因：`browser-notebook-access`（BLOCKED）。浏览器未关（9223 保留）。PicGo 存活。
  证据 `runs/batch-20261022T1000-manual/`（含两张 landing 截图）。摘要
  `sessions/2026-1022-notebooklm-daily.md`。
- 下一步：账号恢复对长期本可编辑访问后从 `jI-5nZgtWc8` 起跑剩余 10 条；failed 不自动重跑。

## 1021 收集端：工作台失访，零 claim 停批（2026-10-21 · muse-spark-1.3-contributor)

- preflight `ready_to_claim`（2454 候选/选中 10 自 `jI-5nZgtWc8` 起，当日已 claim 0/10、剩余 10）。
- 浏览器就绪 `unavailable`：复用隔离画像 headed CDP 9223；到场零标签页，重建长期本
  `c8090f54` 标签后直链与 notebooklm.google.com 中转（含 `/notebook/<id>` 形态）均落
  `location=unsupported` 营销页（本次未见 10-20 的 accessrequest 中间态，直达 unsupported）；
  studio/deck/chat 零配额探针皆无可用页面目标。Google 会话仍在，未输凭据、未点请求权限。
- attempted 0 / **ready 0 / remote_delivered 0** / failed 0 / skipped 10（未耗 claim）；
  当日 claim **0/10、剩余 10**；ledger 现 101 ready / 91 failed，无非终态条目。
- 停止原因：`browser-notebook-access`（BLOCKED）。浏览器未关（9223 保留）。PicGo 存活。
  证据 `runs/batch-20261021T1000-manual/`（含两张 landing 截图）。摘要
  `sessions/2026-1021-notebooklm-daily.md`。
- 下一步：账号恢复对长期本可编辑访问后从 `jI-5nZgtWc8` 起跑剩余 10 条；failed 不自动重跑。

## 1020 收集端：工作台失访，零 claim 停批（2026-10-20 · muse-spark-1.3-contributor)

- preflight `ready_to_claim`（2454 候选/选中 10 自 `jI-5nZgtWc8` 起，当日已 claim 0/10、剩余 10）。
- 浏览器就绪 `unavailable`：复用隔离画像 headed CDP 9223；到场零标签页，重建长期本
  `c8090f54` 标签后先落 `accessrequest` 无权查看页、再自行翻转 `location=unsupported`
  营销页，直链重导航复核一致；Studio `panel:false/0 卡`、来源/deck/chat 皆无可用目标。
  Google 会话仍在，未输凭据、未点请求权限。
- attempted 0 / **ready 0 / remote_delivered 0** / failed 0 / skipped 10（未耗 claim）；
  当日 claim **0/10、剩余 10**；ledger 现 101 ready / 91 failed，无非终态条目。
- 停止原因：`browser-notebook-access`（BLOCKED）。浏览器未关（9223 保留）。证据
  `runs/batch-20261020T1000-manual/`。摘要 `sessions/2026-1020-notebooklm-daily.md`。
- 下一步：账号恢复对长期本可编辑访问后从 `jI-5nZgtWc8` 起跑剩余 10 条；failed 不自动重跑。

## 1019 收集端：2 claim 零交付，工作台抖动停批（2026-10-19 · muse-spark-1.3-contributor)

- preflight `ready_to_claim`（2454 候选/选中 10 自 `oLjVwfUABvw` 起，当日已 claim 0/10、剩余 10）。
  浏览器就绪先 `available` 后抖动：复用隔离画像 headed CDP 9223，长期本 `c8090f54` 经
  notebooklm.google.com 中转打开（Studio 47 卡、来源 23、deck/chat 皆可用）；跑批中途翻转
  unsupported → accessrequest → unsupported。
- attempted 3（耗 claim 2）/ **ready 0 / remote_delivered 0** / failed 2 / 门拦 1（未耗 claim）；
  当日 claim **2/10、剩余 8**；ledger 现 101 ready / 91 failed，无非终态条目。
- 失败（claim 已耗，不自动重跑）：`oLjVwfUABvw` summary suspect-verify 抽取 11/12；
  `ug5PuBXSOkc` isolate-source 面板读空 0 匹配。`jI-5nZgtWc8` claim 前 studio 不可读停批。
- 停止原因：`browser-notebook-access`（BLOCKED）。浏览器未关（9223 保留）。证据
  `runs/batch-20261019T1000-manual/`。摘要 `sessions/2026-1019-notebooklm-daily.md`。
- 下一步：工作台稳定后从 `jI-5nZgtWc8` 起跑剩余 8 条；failed 不自动重跑。

## 1018 收集链续跑：4 claim 换 1 交付，deck 限流停批（2026-10-18 · muse-spark-1.3-contributor)

- preflight `ready_to_claim`（2454 候选/选中 8 自 `AsFK1tC5plU` 起，当日已 claim 2/10、剩余 8）。
  浏览器就绪 `available`：复用现活 headed CDP 9223，长期本 `c8090f54` 可编辑；
  Studio 38 卡、deck/chat 零配额探针皆可用。PicGo 存活（注：探活 POST 误产生远端
  测试文件 `20261018153417089.png`，非候选资产）。
- attempted 4 / **ready 1 / remote_delivered 1** / failed 3 / skipped 4（配额停批）；
  当日 claim **6/10、剩余 4**；ledger 现 101 ready / 89 failed，无非终态条目。
- 成功：`Ohp-aEEupBg`（run-20261018160738-88027 → `2026-1018-1624-playtesting.json`，
  导图 33 节点 4 级 0 折叠；deck 经 viewer-download 回退；三件 200＋sha256 一致，
  push＋远端 blob 回读确认）。
- 失败（claim 已耗，不自动重跑）：`AsFK1tC5plU` export（mindmap 导出命令失败）；
  `HycjDyGIjfQ` generation（信息图 GEN_UNCONFIRMED）；
  `bVDwtA40-iY` upload（两图已传，slides 遇 HTTP 500；本地件齐，可授权后 finish 续传）。
- 停止原因：`quota_block(deck)`（第 5 条 `oLjVwfUABvw` claim 前被限流“几小时后生成”，未耗 claim）。
  浏览器未关（现活 CDP 保留）。证据 `runs/batch-20261018T15*/`；摘要
  `sessions/2026-1018-notebooklm-collect-8batch.md`。
- 下一步：deck 恢复后跑剩余 4 条（`oLjVwfUABvw` 起）；`bVDwtA40-iY` 是否授权 finish 续传待定；
  另两条 failed 不自动重跑。

## 1018 收集链：坏 deck 修补受阻＋首条失败停批（2026-10-18 · muse-spark-1.3-contributor）

- preflight `ready_to_claim`（2454 候选/选中 9，当日已 claim 1/10、剩余 9；9 条自 `R-ftXx3POZM` 起）。
  浏览器就绪 `available`：复用现活 headed CDP 9223，长期本 `c8090f54` 可编辑（未杀浏览器）；
  Studio 38 卡、deck 可立即生成、chat 正常。PicGo 存活。
- 修坏 deck 未完成（按技能阻断）：`9fms9kUzn3Y` 现为 ledger-ready＋已交付，字面 retry 被拒
  （只允许 failed/partial，未耗 claim）；两版 page-asset-capture PPTX 均无中央目录（坏件实锤），
  viewer-download 诊断重取 19.3MB 有效 deck（unzip -l/-t 全过，仅存 /tmp 未发）。
  producer 无修改 ready 的原子接口，补发待消费端 quarantine/补发或改动。证据见
  `sessions/2026-1018-notebooklm-collect-chain.md`。
- 批量 attempted 1 / **ready 0 / remote_delivered 0** / failed 1 / skipped 8；
  当日 claim **2/10、剩余 8**；ledger 现 100 ready / 86 failed，无非终态条目。
  `R-ftXx3POZM`（run-20261018150117-52818）`isolate-source` URL 占位 0 匹配，claim 已耗，
  按授权失败即停批。浏览器未关。send_message 父级同步不可用。
- 下一步待定：坏 deck 补发路径、R-ftXx3POZM 是否修 runner 后新自然日 retry、后 8 条顺延；
  failed 均不自动重跑。

## 1018 收集端 headed 重跑：登录墙，零 claim 停批（2026-10-18 · muse-spark-1.3-contributor）

- 新 preflight `ready_to_claim`（目录候选 2454/选中 10，当日已 claim 0/10、剩余 10；
  10 条自 `9fms9kUzn3Y` 起，与早轮一致）。ledger `99 ready / 85 failed`，无非终态条目，未删改。
- 浏览器就绪 `unavailable`：headed（channel=chrome, headless=False）复用隔离画像
  `~/.local/state/learn-about-games/browser-profile`，长期本 `c8090f54` 直链落
  Google Sign in（Email or phone）页，全程无 notebook 页面目标；
  Studio `panel:false/0`、deck 不可用，chat 字面 true 系登录页假阳性。
  复用画像登录态已过期，未输凭据，未点请求权限（与早轮 unsupported/accessrequest 不同源）。
- attempted 0 / ready 0 / failed 0 / skipped 10 / remote_delivered 0；停止原因
  `browser-notebook-access`（BLOCKED）。浏览器已关，9223 无残留。证据 `runs/2026-1018-headed/`。
  摘要：`sessions/2026-1018-notebooklm-daily-headed.md`。
- 下一步：用户亲手在复用画像 headed 窗口完成 Google 登录（或恢复账号对长期本访问）后从
  `9fms9kUzn3Y` 起跑剩余 10 条；failed 不自动重跑。

## 1018 收集端重跑（权限恢复后）：长期本仍失访，零 claim 停批（2026-10-18 · muse-spark-1.3-contributor）

- 新 preflight `ready_to_claim`（目录候选 2454/选中 10，当日已 claim 0/10、剩余 10；
  10 条自 `9fms9kUzn3Y` 起，与早轮一致）。ledger `99 ready / 85 failed`，无非终态条目，未删改。
- 浏览器就绪 `unavailable`：全新拉起隔离 headless 直连长期本 `c8090f54`，首载短暂渲染出
  notebook 标题/URL 后跳转落 `location=unsupported` 营销页，重导航复核一致；
  按上游指令加查旧本 `880ad454` 同样落 unsupported（与 10-15 同源）。
  Studio/来源/deck/chat 零配额探针皆无可用页面目标；账号仍登录，未点请求权限，未输凭据。
- attempted 0 / ready 0 / failed 0 / skipped 10 / remote_delivered 0；停止原因
  `browser-notebook-access`（BLOCKED）。浏览器已关。证据 `runs/2026-1018-2nd/`。
  摘要：`sessions/2026-1018-notebooklm-daily-rerun.md`。
- 下一步：账号恢复对长期本可编辑访问后从 `9fms9kUzn3Y` 起跑剩余 10 条；failed 不自动重跑。

## 1018 收集端补跑：长期本仍失访，零 claim 停批（2026-10-18 · muse-spark-1.3-contributor）

- 新 preflight `ready_to_claim`（目录候选 2454/选中 10，当日已 claim 0/10、剩余 10；
  10 条自 `9fms9kUzn3Y` 起，与 10-17 续跑起点一致）。ledger `99 ready / 85 failed`，无非终态条目，未删改。
- 浏览器就绪 `unavailable`：全新拉起隔离 headless 复现长期本 `c8090f54` 直链先落 `accessrequest` 无权查看页、
  复核又落 `location=unsupported` 营销页（与 10-15/10-17 同源）；Studio/deck/chat 零配额探针皆无可用目标；
  按技能不得 claim，本轮 claim 消耗 0。账号仍登录，未点请求权限，未输凭据。
- attempted 0 / ready 0 / failed 0 / skipped 10 / remote_delivered 0；停止原因
  `browser-notebook-access`（BLOCKED）。浏览器已关。证据 `runs/2026-1018补跑/`。
  摘要：`sessions/2026-1018-notebooklm-daily.md`。
- 下一步：账号恢复对长期本访问后从 `9fms9kUzn3Y` 起跑剩余 10 条；failed 不自动重跑。

## 1017 收集端续跑：浏览器仍失访，零 claim 停批（2026-10-17 · DSH agent）

- 新 preflight `ready_to_claim`（当日已 claim 1/10、剩余 9；9 候选自 `9fms9kUzn3Y` 起，
  `i5CJWgq256g` 已在册不重复）。ledger `99 ready / 85 failed`，无非终态条目，未删改。
- 浏览器就绪 `unavailable`：全新拉起隔离 headless 复现长期本直链落 `accessrequest` 无权查看页，
  Studio/deck/chat 零配额探针皆不可用；按技能不得 claim，本轮 claim 消耗 0（累计仍 1/10）。
- attempted 0 / ready 0 / failed 0 / skipped 9 / remote_delivered 0；停止原因
  `browser-notebook-access`（BLOCKED）。浏览器已关。证据 `runs/2026-1017-continue/`。
  摘要：`sessions/2026-1017-notebooklm-daily-continue.md`。
- 下一步：账号恢复对长期本访问后从 `9fms9kUzn3Y` 起跑剩余 9 条；failed 不自动重跑。

## 1017 收集端：1 claim 零交付，工作台失访停批（2026-10-17 · DSH agent）

- preflight `ready_to_claim`（2454 候选/选中 10，当日已 claim 0、剩余 10）；开工浏览器就绪
  `available`：隔离 headless CDP 直达长期本 `c8090f54` 可编辑工作台，deck/chat 探针皆可用。
- attempted 2 / **ready 0 / remote_delivered 0** / failed 1 / 预检阻断 1；当日 claim **1/10、剩余 9**；
  ledger 现 99 ready / 85 failed。PicGo 存活、AI-Life-Mentor fetch 成功（本地分叉，交付时按先例合并）。
- 首条 `i5CJWgq256g`（claim 已耗，run-20261017100242-43598）：总结/信息图/导图均就绪，
  演示文稿 2700 秒未现、终检面板读空，记 generation failed，不自动重跑。
  第二条 `9fms9kUzn3Y` claim 前 `studio-read NO_PAGE_TARGET`（未耗 claim）→ 排查发现工作台先掉
  `location=unsupported`，重启后长期本直链落 `accessrequest`“无权查看”页（账号仍登录，未点请求权限）。
- 停止原因：`browser-notebook-access`（BLOCKED）。浏览器已关。证据 `runs/2026-1017-manual/`。
  摘要：`sessions/2026-1017-notebooklm-daily.md`。
- 下一步：恢复自动化账号对长期本访问后重跑剩余 9 条（`9fms9kUzn3Y` 起，未耗 claim）；failed 不自动重跑。

## 1016 收集端：unsupported 恢复，3 claim 换 3 交付，deck 限流停批（2026-10-16 · DSH agent）

- preflight `ready_to_claim`（2454 候选/选中 10，当日已 claim 0、剩余 10）；浏览器就绪
  `available`：隔离 headless CDP 直达长期本 `c8090f54` 可编辑工作台，
  10-15 与 09-24 的 `location=unsupported` 服务端落点阻塞已恢复；deck/chat 探针皆可用。
- attempted 3 / **ready 3 / remote_delivered 3** / failed 0；当日 claim **3/10、剩余 7**；
  ledger 现 99 ready / 84 failed。PicGo 全 200＋sha256 一致，三件皆页面资产后台路径。
- 交付：`QpwgBc1PcVQ`（→ `2026-1016-1021-collaboration-teams.json`，导图 63 节点 3 级）、
  `_4h5kUrYezQ`（→ `2026-1016-1035-collaboration-teams.json`，54 节点）、
  `Sx_IWZHcqUA`（→ `2026-1016-1049-career-industry-practice.json`，60 节点），
  远端 blob 逐字节回读确认。三条首推被消费端超前提交拒绝，隔离 worktree 零重叠合并后推送
  （origin/main=`31c1e26`）；主仓他人未提交改动在位，未动其工作区。浏览器已关。
  证据 `~/.local/state/learn-about-games/notebooklm-daily/runs/2026-1016-manual/`。
  摘要：`sessions/2026-1016-notebooklm-daily.md`。
- 停止原因：`quota_block(deck)`（第 4 条 `i5CJWgq256g` claim 前被限流“几小时后生成”，未耗 claim）。
  下一步：deck 恢复后跑剩余 7 条（`i5CJWgq256g` 起）；failed 不自动重跑。

## 1015 收集端：工作台 location=unsupported，未领取候选（2026-10-15 · DSH agent）

- preflight `ready_to_claim`（2454 候选/选中 10，当日已 claim 0、剩余 10）；浏览器就绪
  `unavailable`：隔离 headless CDP 可达，但长期本直链经浏览器＋纯 curl 双通道均被服务端
  302 到 `notebook.google/?location=unsupported`（与 09-24 1130 轮同源），来源/Studio 不可验证。
- 按 skill 不得 claim：attempted 0 / ready 0 / failed 0 / skipped 10，当日 claim **0/10**；
  ledger 未动（96 ready / 84 failed）。PicGo 存活、AI-Life-Mentor fetch 成功。
- 停止原因：`browser-notebook-access`（BLOCKED）。浏览器已关。证据 `runs/2026-1015-manual/`。
  摘要：`sessions/2026-1015-notebooklm-daily.md`。
- 下一步：查 unsupported 落点恢复工作台后重跑当日 preflight；本轮 10 条顺延；failed 不自动重跑。

## 每日自动收集已取消（2026-10-14 · DSH agent）

决策：無涘（取消每日自动化任务） ｜ 记录：DSH agent ｜ 2026-10-14T13:50:00+08:00

- `com.lag.notebooklm-daily-batch` 已 bootout 并删除 LaunchAgents 内 plist，`launchctl list` 无残留；
  从未触发过一次自动运行，ledger 当日 claim 保持 0/10。仓库 `automation/` 三件留档未删，
  重启只需复制 plist＋bootstrap。goal 已 blocked，不再跟进。详见 `sessions/2026-1014-notebooklm-daily-automation.md`。

## 每日自动收集改走 DSH 内同模型 agent（2026-10-14 · DSH agent）

决策：無涘（B 全自动每日批量＋固定范围授权：≤10 claim/串行1/重试0，配额停批；定时跑借用 dsh 内 opencode muse-spark-1.3-contributor） ｜ 记录：DSH agent ｜ 2026-10-14T13:50:00+08:00

- launchd `com.lag.notebooklm-daily-batch` 每天 08:00 触发 `automation/notebooklm-daily-agent.sh`，
  boot 同模型 headless agent，按 `automation/notebooklm-daily-prompt.md` 跑 skill 批量；
  已 bootstrap＋enable，互斥锁防重叠，手动批量仍用 `run-notebooklm-batch.sh`。
- 验证 0 claim：headless 探针＋agent 全链探针（preflight `ready_to_claim`、剩余 10/10）。
  10-12 的 7 条 failed 不自动重跑；首轮自动运行待 goal 回合验日报。详见 `sessions/2026-1014-notebooklm-daily-automation.md`。

## 研究目录由GPA承载（2026-10-14 · Codex）

更新：2026-10-14T00:52:02.944855+08:00；记录：Codex。本站聚焦游戏变迁、设计知识与学习资源；研究组织、机构、学位与申请由GPA承载。原生搜索/筛选/关联学位界面完整迁至GPA，本站移除目录读取代码，导航/首页直达GPA，旧 /ecosystem/ 保留迁移说明；固定外链不传递页面查询参数。没有复制公共事实库。

本地262单测、160页构建、16定向Chromium测试通过；GPA 390/1280布局与实际关联交互核验通过。界面独立审查无阻断。本站6e61526已由run38433494000成功部署，160浏览器测试通过/4条件跳过；线上首页/迁移说明字节匹配，固定跳转及GPA返回入口已核。公共数据统一由GPA发布，游戏知识目录未改。


## 全球游戏研究组织目录更新（2026-10-13 · Codex）

更新：2026-10-13T21:41:29.786844+08:00；记录：Codex。研究生态现读取228条研究组织、50个国家/地区，其中美国47条。新增110条公共收录，1条游戏范围未证实记录转入待核；209已核、11部分、6历史、2筹建分别标注。条目包括正式研究中心、实验室、研究组、网络，以及有持续游戏研究职责的院系/档案组织；独立子组可单列，计数不是大学数量或全球完整性证明。

公共事实继续由GPA统一发布，LAG原生页直接读取research-ecosystem.json，无第二份手工目录。教师/学位数据未改，不承载私人适配评分或申请判断。别名及历史状态按官方证据核对，未将普通课程、单一活动或仅XR范围的单位自动当成游戏研究组织。

数据发布及后续公共链接修正均通过镜像/Pages；LAG源码4b590ae、run38402820168构建/Chromium/部署成功。本地265测试/159页构建，线上228条、美国47条及新统计说明可见；NYU Game Center与Game Innovation Lab明确分列。三份公开数据字节校验一致。仍有官方访问受阻与范围待核候选，未计作已核。完整研究原文和对话在私有维护归档登记，本文件仅记录公共交付。

## 博士申请经验文章收录（2026-10-13 · Codex）

新增egggrass《欧洲游戏研究博士申请经验分享》至职业与行业实践。署名导读与个案边界位于访问版本展开区，原文链接保留；不转载全文，不据文章修改官方招生事实。canonical URL/标题去重后新增1资源与indienova来源；现45来源/5438资源/5591访问版本。用户Web Clipper全文为本轮内容核对依据，微信在线自动访问受阻未冒充成功。目录及既有265测试、159页构建通过；实际浏览器搜索egggrass仅1条。公开发布d1ee18c、run38342523647构建/Chromium/部署成功；线上HTML与本地逐字一致，公开搜索标题/署名/边界已核。回执见sessions/2026-1013-article-intake.md及evidence/2026-1013-article-intake.json。

## 原生研究中心、共享公共数据与覆盖纠正（2026-10-13 · Codex）

用户要求取消 iframe 式整合，研究中心原生呈现，公共数据统一维护，私人判断留 Radar；追加指出筛选遮挡、坐标缺失、教师零值误导与 CI 失败。

已实现公共四产物流程：118 中心、234 机构、281 学位项目共用 research-ecosystem.json；中心来源只读 V2 官方身份事实，摘录可复现、严格字段白名单，日常 refresh-gpa 已接线。45 中心可按正式 ID 关联公共机构；73 未猜配。没有把关系图的同名显示合并当成事实。LAG 原生搜索/地区/方向/中心→机构→院系学位→中心往返，直接读统一发布文件，无数据副本。

GPA 筛选折叠且限高，列表独立滚动，1280×650 实测可见4条完整记录；教师零记录改为名册待补，非零标已收录，线上/联合/多校区与城市待核分开。LAG CI 10dd88e 曾失败于动态 select 标签匹配，已修正 aria-labelledby；实测又修复 reset 时机，地区筛选10条→清除恢复118条已验证。最终 LAG run38279991282 的 build/deploy 全通过，GPA mirror38279992419通过，线上字节与本地一致；见 `sessions/2026-1013-native-ecosystem-and-coverage.md`。

**数据覆盖未完成**：公开教师/学位快照仍 2026-09-17。193 根机构中42未上图（24缺城市、13多地、4线上、1联合）；110个有学位项目的根机构暂无已录教师。内部来源候选需在公共目录侧另行审校，本轮没有替换既有已审学位或人员数据。缺口按公开当前任职边统计，不是全校人数；未进行新的逐校官网补查。

验证：Radar12回归、GPA25单测/结构/语义/25文件镜像门禁、LAG265单测与158页构建通过；线上发布结果及明确未决见本场摘要。既有私人成员/评分与其他会话改动保留。


## 研究生态公开入口（2026-10-12 · Codex）

用户确认先统一入口与数据、私人判断不公开。首页及主导航新增 `/ecosystem/`，直接展示已发布 GPA 目录，同一公开源与机构标识，不复制 JSON、不新建目录维护或私有 Radar 接口。框架加载不传递上层筛选/query，来源使用 no-referrer；页面明确收录范围不等于全部研究中心或正在招生。作品创新图谱原有语义保持。

本地 check、262 单测、158 页构建通过，浏览器实际加载 GPA 公开数据；代码 `63704e8` 已推送。远端完整 Chromium 浏览器门禁及发布 run 38247069713 已通过；公开 HTML 与本地构建逐字节一致。回执见 `sessions/2026-1012-ecosystem-integration.md`。收集端下方进度独立保留，本轮未修改浏览器采集、NotebookLM 或交付队列。


## 1945 收集端收官：轮换新本＋10 retry 换 3 交付，AI 配额限流停批；待定 7 retry

决策：無涘（①轮换长期本新建；②昨日 10 failed 新自然日 retry；③本批 ≤10/串行1/重试0 确认执行） ｜ 记录：DSH agent ｜ 2026-10-12T19:45:00+08:00

- preflight `ready_to_claim`（2454 候选/选中 10，当日已 claim 0、剩余 10）；浏览器就绪可用，
  长期本 `2ce16a4b` 上限只读复核仍在，deck/chat 当时可用。
- 轮换：旧本 `880ad454` 确认不可复用（09-10 多来源混杂记）；新建长期本 `c8090f54`
  （Learn About Games 长期本 2026-10-12），空本可导入；旧本来源未删。
  runner/finish 硬编码 notebook_url 改为 `NOTEBOOK_URL`（`LAG_NOTEBOOK_URL` 可覆盖）；
  `studio_cards()` 允许 0 来源空基线。vitest card-wait 9 例通过。
- attempted 10（全为显式 retry，耗 claim 10）/ **ready 3 / remote_delivered 3** / failed 7；
  当日 claim **10/10、剩余 0**；ledger 现 **94 ready / 83 failed**。
- 交付：`xoh15qANv-w`（→ `2026-1012-1850-collaboration-teams.json`）、
  `Qj6dCd8KPKc`（→ `2026-1012-1903-production-iteration.json`）、
  `IbJfZS0o2kg`（→ `2026-1012-1917-narrative-expression.json`），上传全 200＋sha256 一致、
  远端 blob 回读确认。两次首推被消费端超前提交拒绝，零重叠 merge 后只重跑交付脚本。
- 失败（AI 用量配额，claim 已耗，不自动重跑）：`EqyOi1TPWqM` generation 无生成按钮；
  `HgYcgfO7P4I` extract 4/5；`VvVcKGC3w6g`/`3vtR-m0U7TY`/`p5plb-zU5F8`/`o_NGucEip08`/
  `NR0Icd98Z4o` ask `no send button`。配额文案“11:38 PM 后可用”。
- 停止原因：`quota_block(chat/AI)`＋当日 claim 耗尽。
  未写 PKM/建 Issue/触发 Daily Check-in/发布网站。浏览器已关。证据：`runs/retry-batch-20261012-driver.log`。
  摘要：`sessions/2026-1012-notebooklm-daily.md`。
- 下一步待無涘定：① 7 条 failed 新自然日是否 retry（`EqyOi1TPWqM` 先核对滞后信息图去重）；
  ② 预检 10 条新候选（`-jM9Tx6AVIE` 起）顺延。

更新于 2026-10-12 · 记录者 DSH agent（本会话）

## 1550 收集端收官：10 claim 零交付，长期本来源上限停批；待定轮换＋retry

决策：無涘（常规批次每次默认执行：本批 ≤10/串行1/重试0；2026-10-09 明示“每次都批准，写回项目信息”，本批当面确认后执行） ｜ 记录：DSH agent ｜ 2026-10-11T15:50:00+08:00

- preflight `ready_to_claim`（2454 候选/选中 10，当日已 claim 0、剩余 10）；浏览器就绪 `available`
  （隔离 headless 9222，长期本可编辑，Studio 227 卡、deck 可立即生成、chat 可用；昨日 deck 限流已恢复）。
- attempted 10（耗 claim 10）/ **ready 0 / remote_delivered 0** / failed 10；
  当日 claim **10/10、剩余 0**；ledger 现 **91 ready / 86 failed-partial**。
- 失败：10 条同签名，claim 后 `import-source` 阶段 `STEP1: no dialog`
  （`xoh15qANv-w`、`Qj6dCd8KPKc`、`IbJfZS0o2kg`、`EqyOi1TPWqM`、`HgYcgfO7P4I`、
  `VvVcKGC3w6g`、`3vtR-m0U7TY`、`p5plb-zU5F8`、`o_NGucEip08`、`NR0Icd98Z4o`），
  run ID 已记 ledger，不自动重跑。
- 根因：长期本（`2ce16a4b`）来源面板明示“已达到来源数量上限”；添加来源按钮点击后无 dialog。
  系 skill §3 轮换条件，非视频各自问题。
- 停止原因：`source_limit(notebook-2ce16a4b)`＋当日 claim 耗尽。
  未写 PKM/建 Issue/触发 Daily Check-in/发布网站。浏览器已关。证据：`runs/2026-1011T15*/`。
  摘要：`sessions/2026-1011-notebooklm-daily.md`。
- 下一步待無涘定：① 是否轮换长期本（不删既有资产依赖来源）；② 10 条 failed 是否新自然日用 retry 显式重跑。

更新于 2026-10-11 · 记录者 DSH agent（本会话）

决策：無涘（常规批次每次默认执行：本批 ≤10/串行1/重试0；2026-10-09 明示“每次都批准，写回项目信息”） ｜ 记录：DSH agent ｜ 2026-10-10T18:20:00+08:00

- preflight `ready_to_claim`（2454 候选/选中 10，当日已 claim 0、剩余 10）；浏览器就绪 `available`
  （隔离 headless 9222，长期本可编辑，Studio 219 卡、deck 当时可立即生成、chat 可用）。确认后才 claim。
- attempted 4（耗 claim 3）/ **ready 2 / remote_delivered 2** / failed 1 / deck 门拦 1（未耗 claim）；
  当日 claim **3/10、剩余 7**。
- 交付：`youtube-rdDRQ6IeyrU`（→ `2026-1010-1746-narrative-expression.json`，导图 39 节点 3 级；
  首推被消费端超前提交拒绝，零重叠合并后只重跑交付脚本，blob 回读确认）、
  `youtube-_xbGK_5wlfs`（→ `2026-1010-1806-design-fundamentals.json`，42 节点 3 级，一次推送）。
  两条上传全 200＋sha256 一致。
- 失败：`youtube-fYCcxHwPRXo` 信息图＋导图已提交后 deck 中途限流记 generation failed（claim 已耗，不自动重跑）。
- 停止原因：`quota_block(deck)`（`youtube-xoh15qANv-w` claim 前被限流“几小时后生成”，未耗 claim）。
  未写 PKM/建 Issue/触发 Daily Check-in/发布网站。浏览器已关。证据：`runs/2026-1010-manual/`。
  摘要：`sessions/2026-1010-notebooklm-daily.md`。
- 下一步待無涘定：deck 恢复后跑剩余 7 条（`xoh15qANv-w` 起）；failed 是否修 runner 后 retry。

更新于 2026-10-10 · 记录者 DSH agent（本会话）

## 1410 收集端收官：9 claim 换 2 交付，deck 限流停批；常规批次每次默认执行已确认

决策：無涘（常规批次每次默认执行：本批 ≤10/串行1/重试0；2026-10-09 明示“每次都批准，写回项目信息”） ｜ 记录：DSH agent ｜ 2026-10-09T14:10:00+08:00

- preflight `ready_to_claim`（2454 候选/选中 10，当日已 claim 0、剩余 10）；浏览器就绪 `available`
  （隔离 headless 9222，长期本可编辑，Studio 216 卡、deck 当时可立即生成、chat 可用）。确认后才 claim。
- attempted 10（耗 claim 9）/ **ready 2 / remote_delivered 2** / failed 7 / deck 门拦 1（未耗 claim）；
  当日 claim **9/10、剩余 1（deck 限流未用）**。
- 交付：`Z0TMRCTuKsc`（→ `2026-1009-1229-production-iteration.json`，导图 30 节点 3 级；
  首推被消费端超前提交拒绝，零重叠合并后只重跑交付脚本，blob 回读确认）、
  `Q3Scw3dzxWE`（→ `2026-1009-1407-level-spatial-design.json`，53 节点 3 级，一次推送）。
  两条上传全 200＋sha256 一致。
- 失败：`smNiyzAkOQs` 导出空捕获；`BLzWLIk0_e8`/`qNQnW7cbYsw`/`9D0WOL9LFvQ` 总结抽取超时；
  `t8uPyazzWzE` 隔离 0 匹配；`tq2n-DEUiVw` 验证抽取超时；`lk-gXFMkCMU` 信息图 2700 秒未现。
  claim 均已耗，不自动重跑。中途 Studio 空读拦停一次后复探恢复，resume 属已批准范围续跑。
- 停止原因：`quota_block(deck)`（`rdDRQ6IeyrU` claim 前被限流“几小时后生成”，未耗 claim）。
  未写 PKM/建 Issue/触发 Daily Check-in/发布网站。浏览器已关。证据：`runs/2026-10-09T0800-manual/`。
  摘要：`sessions/2026-1009-notebooklm-daily.md`。
- 下一步待無涘定：deck 恢复后跑剩余 1 条（`rdDRQ6IeyrU` 起）；7 条 failed 是否修 runner 后 retry。

更新于 2026-10-09 · 记录者 DSH agent（本会话）

## 1140 收集端收官：3 claim 换 3 交付，deck 限流停批；首条补推一次 push 竞态

决策：無涘（本批 ≤10/串行1/重试0，已批准） ｜ 记录：DSH agent ｜ 2026-10-08T11:40:00+08:00

- preflight `ready_to_claim`（2454 候选/选中 10，10-08 新自然日剩余 10）；浏览器就绪 `available`
  （隔离 headless 9222，长期本可编辑，Studio 198 卡、deck 当时可立即生成、chat 无限额）。确认后才 claim。
- attempted 4（耗 claim 3）/ **ready 3 / remote_delivered 3** / failed 0 / deck 门拦 1（未耗 claim）；
  当日 claim **3/10、剩余 7**。
- 交付：`UTE_bVUeHCQ`（→ `2026-1008-1058-systems-mechanics.json`，导图 51 节点 4 级；
  首推被消费端超前提交拒绝，零重叠合并后只重跑交付脚本，blob 回读确认）、
  `jabxQvibuvQ`（→ `2026-1008-1116-design-fundamentals.json`，39 节点 3 级，一次推送）、
  `yj5pYktC3X8`（→ `2026-1008-1135-production-iteration.json`，一次推送）。
  三条上传全 200＋sha256 一致。
- 停止原因：`quota_block(deck)`（`smNiyzAkOQs` claim 前被限流“几小时后生成”，未耗 claim）。
  未写 PKM/建 Issue/触发 Daily Check-in/发布网站。浏览器已关。证据：`runs/2026-10-08T1035-manual/`。
  摘要：`sessions/2026-1008-notebooklm-daily.md`。
- 下一步待無涘定：deck 恢复后跑剩余 7 条（`smNiyzAkOQs` 起）。

更新于 2026-10-08 · 记录者 DSH agent（本会话）

## 1730 收集端收官：4 claim 换 3 交付，deck 限流停批；_qqGXjNI isolate 0 匹配

决策：無涘（本批 ≤10/串行1/重试0，已批准） ｜ 记录：DSH agent ｜ 2026-10-06T17:30:00+08:00

- preflight `ready_to_claim`（2454 候选/选中 10，10-06 新自然日剩余 10）；浏览器就绪 `available`（隔离 headless 9222，长期本可编辑，Studio 189 卡、deck 当时可立即生成、chat 可用）。确认后才 claim。
- attempted 5（耗 claim 4）/ **ready 3 / remote_delivered 3** / failed 1 / deck 门拦 1（未耗 claim）；当日 claim **4/10、剩余 6**。
- 交付：`WUNygTII6p0`（→ `2026-1006-1649-chinese-industry-cross-discipline.json`，导图 45 节点 3 级）、`HfUqTNiiSDI`（→ `2026-1006-1707-design-fundamentals.json`，39 节点 4 级）、`9j3I3owY8a8`（→ `2026-1006-1727-systems-mechanics.json`，46 节点 3 级）。三条上传全 200＋sha256 一致，push＋远端 blob 回读确认，无冲突。
- 失败：`_qqGXjNI-_Y` 在 `isolate-source` 0 匹配（import URL 占位→keep 别名失效，与 10-05 wUQ/xae 同签名，claim 已耗，不自动重跑）。
- 停止原因：`quota_block(deck)`（`UTE_bVUeHCQ` claim 前被限流“几小时后生成”，未耗 claim）。未写 PKM/建 Issue/触发 Daily Check-in/发布网站。浏览器已关。证据：`runs/2026-10-06T1600-manual/`。摘要：`sessions/2026-1006-notebooklm-daily.md`。
- 下一步待無涘定：① 三条 0 匹配是否修 runner 后 retry；② deck 恢复后跑剩余 6 条（`UTE_bVUeHCQ` 起）；③ 其余 failed 不动。

更新于 2026-10-06 · 记录者 DSH agent（本会话）

## 0455 收集端收官：5 claim 换 2 交付，deck 限流停批；push 竞态合并恢复

决策：無涘（本批 ≤10/串行1/重试0，已批准；oDC4Rzh1viw 再 retry 一次，已批准） ｜ 记录：DSH agent ｜ 2026-10-05T04:55:00+08:00

- preflight `ready_to_claim`（2454 候选/选中 10，10-05 新自然日剩余 10）；浏览器就绪 `available`（隔离 headless 9222，长期本可编辑，deck 当时可用）。确认后才 claim。
- attempted 6（耗 claim 5）/ **ready 2 / remote_delivered 2** / failed 3 / deck 门拦 1（未耗 claim）；当日 claim **5/10、剩余 5**；ledger **81 ready / 67 failed / 0 generating**。
- 交付：`oDC4Rzh1viw` retry（run…48122 → `2026-1005-0212-production-iteration.json`，导图 3 级 0 折叠）、`5lNDq5yZKJE`（→ `2026-1005-0232-practitioner-interviews-podcasts.json`，54 节点）。两条 push 均被消费端超前提交拒绝（fetch first）→ 确认零重叠（远端只加 briefings＋pkm-index）后合并，**只重跑交付脚本**，blob 回读确认。
- 失败：`wUQ1hFp1_Zs`、`xae7FYq7g2U` 连续同签名（import 见 URL 占位 → resolve 0 匹配，疑列表竞态）；`rPeeaqA2St0` 三卡齐但导出双路径失败（asset cdp 超时；下载控件 card not found），finish 续跑亦败。均不自动重跑。
- 停止原因：`quota_block(deck)`（`_qqGXjNI-_Y` claim 前被限流“几小时后生成”，未耗 claim）。未写 PKM/建 Issue/触发 Daily Check-in/发布网站。浏览器已关。证据：`runs/2026-10-05T0148-manual/`。摘要：`sessions/2026-1005-notebooklm-daily.md`。
- 下一步待無涘定：① 两条 0 匹配是否修 runner 后 retry；② rPee 是否再试导出（不耗 claim）；③ deck 恢复后跑剩余 5 条（`_qqGXjNI-_Y` 起）。

更新于 2026-10-05 · 记录者 DSH agent（本会话）

## 0130 修复收官（無涘授权 2 项）：401 两条续传交付＋标题规则修好跑通 1 条；oDC 待定

决策：無涘（① upload-401 只重跑上传＋发布＋交付；② 修标题后 retry） ｜ 记录：DSH agent ｜ 2026-10-04T01:30:00+08:00

- ① `fYBvYWf_dTg`、`1xWg54mdQos`：本地件齐（mindmap-verification.json 按 driver-log 实测值补记：56 节点 3 级／86 节点 4 级），经 producer `retry` 取新 run（旧失败保留在 attempt_history），`finish --reuse-artifacts` 上传＋发布＋交付一次通过（401 已消失），两条皆 **FINISH_OK、远端 blob 回读确认**，不耗 NotebookLM 生成。
- ② 标题不一致两条未改 catalog（网站可见数据不动），改为修 runner：`title_matches` 新增“归一化连续子串＋≥2 token”即过（0.53/0.74 的真标题放行；09-18 Ultima/Galaxies 串台仍拒绝；单 token 仍守 0.75）。回归 `notebooklm-source-identity` 11/11＋相关两套件 12/12 全绿。提交 **`0938ef4`** 已推送。
- `miu3ldl-nY4` retry 后全链路 **ITEM_OK＋远端交付**（`2026-1004-0056-narrative-expression.json`，导图 46 节点 3 级）；`oDC4Rzh1viw` retry 在 mindmap 提交后遇 CDP `Runtime.evaluate` 超时记 generation failed（SUBMIT 本体 ok:true，疑似通道瞬断；claim 已耗）。
- 今日（10-04）claim 用 4（4 次 retry）、**剩余 6**；ledger **79 ready / 65 failed / 0 generating**。浏览器已关，无残留。未写 PKM/建 Issue/触发 Daily Check-in/发布网站。
- 下一步待無涘定：oDC4Rzh1viw 是否再 retry 一次（规则已修＋源已隔离，成功概率高，再耗 1 claim）；其余 failed 不动。

更新于 2026-10-04 · 记录者 DSH agent（本会话）

## 2315 收集端收官：4 条交付（2 条补推），当日 10 claim 用尽；PicGo github 401 间歇复发

决策：無涘（本批 ≤10 / 串行 1 / 自动重试 0，已批准） ｜ 记录：DSH agent ｜ 2026-10-03T23:15:00+08:00

- preflight `ready_to_claim`（2454 候选/选中 10，当日已 claim 0、剩余 10）；浏览器就绪 `available`（长期本 `2ce16a4b…` 可编辑、Studio 157 卡、deck 可立即生成、chat 可用）。批次前按 skill＋批量调用规则确认后才 claim。
- attempted 10 / **ready 4 / remote_delivered 4** / failed 6；当日 claim **10/10 用尽、剩余 0**；ledger **76 ready / 68 failed / 0 generating**。
- 交付：`youtube-axkPXCNjOh8`（炉石 UI → `2026-1003-0037-collaboration-teams.json`，导图 44 节点 3 级）、`youtube-pLbmZT70rtA`（Stanley Parable 喜剧 → `2026-1003-0055-narrative-expression.json`）、`youtube-B11RlHZsmGE`（PCG → `2026-1003-2233-production-iteration.json`）、`youtube-wHqbKFGyCdQ`（→ `2026-1003-2307-narrative-expression.json`）。后两条首推被消费端超前提交拒绝（non-fast-forward），零重叠合并后**只重跑交付脚本**，远端 blob 已回读。
- 失败：`fYBvYWf_dTg`、`1xWg54mdQos` 均在 slides 上传遇 PicGo github 后端 **401**（runner 侧报 HTTP 500；PNG 已传成功、22MB PPTX 被拒；本地三件齐全，可续传）；`zB0vUMKkmuI` isolate 前 0 匹配；`miu3ldl-nY4`、`oDC4Rzh1viw` 导入标题与 catalog 精确不一致（Metagame Balance For eSports… / The GDC 2018 Micro Postmortems）；`zqQPFeiiUKg` summary 抽取失败。失败 claim 均已消耗，不自动重跑。
- 注意：401 是间歇性的（B11RlH 约 22:30 上传成功），非持续凭证失效；09-27 同类 401 曾自行恢复。未写 PKM/建 Issue/触发 Daily Check-in/发布网站。浏览器已关，无残留。证据：`runs/2026-09-30T1000-manual/`（preflight.json、browser-readiness.json、batch-driver.log、batch-driver-resume.log、report.json）。
- 下一步待無涘定：① 两条 upload-401（本地件齐）是否授权只重跑上传＋发布＋交付（不耗 claim、不调 NotebookLM）；② 两条标题不一致是否修 catalog 后用 retry（耗新 claim）；③ 其余 failed 均不自动重跑。

更新于 2026-10-03 · 记录者 DSH agent（本会话）

## 1215 收集端收官：2 条交付，deck 限流停批；修掉静默丢失败记录的 runner 缺陷

决策：無涘（跑满 10 条 / 串行 1 / 自动重试 0；quota_block 即停当天） ｜ 记录：DSH agent ｜ 2026-09-29T12:15:00+08:00

- preflight `ready_to_claim`（2454 候选/选中 10，当日已 claim 0、剩余 10）；浏览器就绪 `available`（长期本 `2ce16a4b…` 可编辑、Studio 147 卡、deck 可立即生成、chat 可用）。批次前按 skill ＋批量调用规则确认后才 claim。
- attempted 5 / **ready 2 / remote_delivered 2** / failed 2 / skipped 5；当日 claim 用 4、**剩余 6 未动**；ledger **72 ready / 62 failed / 0 generating**。
- 交付：`youtube-vX3kjPgvcFU`（Clash of Clones → `2026-0929-1140-design-fundamentals.json`，导图全展开 4 级 0 折叠 77 节点，blob 已回读）、`youtube-8_KBjd0iaCU`（Klei 2D 动画 → `2026-0929-1158-narrative-expression.json`，48 节点 3 级）。首件首推被消费端新提交拒绝，零重叠合并后**只重跑交付脚本**，未重调 NotebookLM。
- 失败：`youtube-W20t1zCZv8M`、`youtube-NwPIoVW65pE` 均在 generation 阶段遇 deck 限流，claim 已消耗、计 per-candidate failed，不自动重跑。第 5 条 `youtube-axkPXCNjOh8` 在 claim 前被 deck 门拦下（`claim_consumed=false`、无 ledger 条目）→ `quota_block(deck)` 停止当天。
- **修掉一条静默丢失败记录的缺陷**：`main()` 的 `state` 被 deck 限流复探分支改绑成 gate JSON，导致 `producer fail --state-dir str(state)` 写错目录且被 `check=False` 吞掉——两条 claim 已消耗的候选打印了 `ITEM_FAIL` 却永远停在 `generating`。复探变量改名 `gate_state`；`tests/lib/notebooklm-fail-state-dir.test.ts` 3 例用 AST 读真身绑定（已反向验证能捕获该 bug）；全量单测 **261 通过**（+3）。两条 stranded 记录已用 producer `fail` 手工补记。
- 未写 PKM/建 Issue/触发 Daily Check-in/发布网站。浏览器已关，无残留。证据：`runs/2026-09-29T1055-manual/`（preflight.json、browser-readiness.json、batch-driver.log、report.json）；摘要：`sessions/2026-0929-notebooklm-daily.md`。
- 下一步：deck 额度恢复后（几小时）可继续跑剩余 6 条（`youtube-pLbmZT70rtA` 起）；既有 failed 均不自动重跑。

更新于 2026-09-28 · 记录者 DSH agent（本会话）

## 1205 收集端收官：凭证恢复，续传 1 条＋新交付 3 条，deck 限流停批

决策：無涘（启动常规批次 ≤10/串行1/重试0；先续传验证凭证；授权 retry+finish 续传 2owa2s8GdlM） ｜ 记录：DSH agent ｜ 2026-09-28T12:05:00+08:00

- preflight `ready_to_claim`（2454 候选/选中 10，当日已 claim 0、剩余 10）；浏览器就绪 `available`（Studio 138 卡、deck 即时可生成、chat 可用）。批次前按 skill＋批量调用规则三问确认后才 claim。
- **09-27 的 PicGo github 401 已恢复**：续传与 3 条新条目的全部 12 次上传皆 200＋sha256 一致，含 15–20MB deck。凭证侧阻塞解除。
- attempted4 / **ready4 / remote_delivered4** / failed0；当日 claim 用 4、**剩余 6 未动**；ledger **70 ready / 60 failed / 0 generating**，无遗留。
- 交付：`youtube-2owa2s8GdlM`（续传 → `2026-0928-1104-narrative-expression.json`，blob `173494e9`；首推被消费端超前拒绝，零重叠合并后只重跑交付脚本）、`youtube-W9gGjRhogPU`（→ `2026-0928-1124`，导图 37 节点）、`youtube-HpjbkKjqPE8`（→ `2026-0928-1141`，45 节点，URL 占位＋keep-alias 隔离成功）、`youtube-LNidsMesxSE`（→ `2026-0928-1159`，96 节点 4 级）。导图均为全部展开 3＋级、折叠 0，三件皆页面资产后台路径。
- 停止原因：`quota_block(deck)`——第 4 条 `youtube-vX3kjPgvcFU` 在 claim 前 deck 门被限流（`claim_consumed=false`，无 ledger 条目），停止当天剩余批次。账号级节流，换 notebook 无用。
- 未写 PKM/建 Issue/触发 Daily Check-in/发布网站。浏览器已关，无残留。证据：`runs/2026-09-28T1056-manual/` 及 `runs/2026-09-28T1105-item-2owa2s8GdlM-resume/`。摘要：`sessions/2026-0928-notebooklm-daily.md`。
- 下一步：deck 额度恢复后（几小时）可继续跑剩余 6 条（`youtube-vX3kjPgvcFU` 起）；既有 failed 均不自动重跑。

更新于 2026-09-27 · 记录者 DSH agent（本会话）

## 0300 收集端收官：runner 已修并验证，上传凭证 401 停止批次

决策：無涘（授权修 runner 再跑批） ｜ 记录：DSH agent ｜ 2026-09-27T03:00:00+08:00

- 修：`await_source_settled()`（隔离前至多等 180 秒 URL 占位消失）＋ `nblm-isolate-source.cjs --keep-alias`（catalog 标题第二精确身份）；全量单测 **258 通过（+3）**；真机三项验证（不存在拒判无副作用 / 真实标题 60 pass 隔离成功 / 主 miss＋别名命中成功），重载恢复 61/61 全选。提交 **`40780d0`** 已推送（仅 5 个自有文件；`cdp.cjs` 的 clickxy/dlto 系既有他人改动，未动）。
- 跑：`youtube-2owa2s8GdlM`（Luck and Skill）修后流水线全通到导出——总结 2870 字、三卡就绪（match_n=1）、导图全部展开 3 级 0 折叠 56 节点、deck 本地 15,167,237B；信息图＋导图已上传（200、sha256 一致）。
- 停：deck PUT 被 PicGo github 后端连拒两次 `401 Bad credentials`（02:55/02:57，15MB 传 107 秒后拒；证据 PicGo 日志）；同一凭证 02:52–02:53 两张 PNG 正常。判为凭证侧系统阻塞，非瞬时抖动，不再烧 claim。
- 全日账（ledger 实证）：claim 4（sibling 1＋本会话 3），**剩余 6**；ready 66 / failed 61；无遗留 generating。三条本会话 failed 均保留，不自动重跑。`2owa2s8GdlM` 凭证修好后可用 `finish-notebooklm-item.py` 续传（信息图复用、导图重验、deck 重传）。
- 未交付、未写 PKM/建 Issue/触发 Daily Check-in/发布网站。浏览器已关，无残留。证据：`runs/2026-09-27T0003-manual/report.json`、`2026-09-27T0129-item-2owa2s8GdlM/`。
- 下一步待無涘定：检查 PicGo github 凭证（token 是否过期/被撤，09-24 批次同链路正常）；修好后先续传本条，再跑剩余 6 条。另：sibling 会话已停批，本会话为单主；但 `cdp.cjs` 与 dialogues 仍有他人未提交改动，提交时注意隔离。

## 0055 收集端：首条 isolate 同签名失败，确认并发归属后停批

决策：無涘（本批 ≤10/串行1/重试0，已批准） ｜ 记录：DSH agent ｜ 2026-09-27T00:55:00+08:00

- preflight `ready_to_claim`（2454 候选/选中 10，当日已 claim 0、剩余 10）；浏览器就绪 `available`（Studio 135 卡、deck 即时可生成、chat 可用）。DSH 后台作业式 Chrome 会随作业退出，必须用 nohup-detached 方式保活；runner 随后用同 profile 在 9222 另起浏览器并挤掉了本会话的 9223 实例（该关闭经無涘授权，见 0047 条）。
- 本会话 attempted1 / ready0 / remote_delivered0 / **failed1** / skipped9：`youtube-iVBCBcEANBc`（run-20260927004349-36353，claim 已耗）在 `isolate-source` 失败，与 0047 条的两条同签名——导入 URL 占位 → 隔离中途翻牌为真实标题 → keep 失效 0 匹配。runner 已记 producer failed；无授权不重跑。
- 全日账（ledger 实证）：claimed 3（本会话 1 + sibling 会话 2）、剩余 7、generating 0、ready 66 / failed 60。预检阻塞的一次 studio-read 未耗 claim，已重检确认。
- 笔记本现状：61 来源、0 URL 占位（元数据已解析）；三条新导入均未隔离，后续隔离须处理。未做上传/交付/PKM/Issue/Daily Check-in/网站动作。
- 停止原因：`isolate-source` 系统性失败 + 跨会话 claim 池须单主认领。证据：`runs/2026-09-25T153000-manual/`（目录名日期为旧，内为 09-27 实际时间戳）及 `runs/2026-09-27T004342-item-iVBCBcEANBc/`。下一步待無涘定（修 runner keep 双身份 / 单会话认领 / 留待明日），failed 不自动重跑。

更新于 2026-09-27 · 记录者 DSH agent

## 0047 收集端收官：系统性 isolate 缺陷连败两条，停批保剩余额度

决策：無涘（批准本批 ≤10/串行1/重试0；并发浏览器属無涘另一任务，已授权关闭） ｜ 记录：DSH agent ｜ 2026-09-27T00:47:00+08:00

- preflight ready_to_claim（2454 候选/选中 10）；首条 `youtube-iVBCBcEANBc` 因 ledger 已 failed 被 producer 拒领（不耗 claim，未动旧记录）。
- 浏览器可用：授权关闭并发 9223 浏览器后，全新 headless 9222 长期本完整渲染（59 来源、chat、Studio 134 卡），deck/chat 零配额探针皆可用。空白渲染根因为 2 天残留浏览器，与服务端无关。
- attempted2 / ready0 / remote_delivered0 / **failed2** / skipped8；全日 claim 2/10，**剩余 8**；ledger 无遗留 generating。
- 两条同签名失败（`isolate-source`）：导入时卡片为 URL 占位（keep=video-id），约 1 分钟内解析出真实标题（Tokyo Jungle…/RPG Development…），60 来源逐个取消勾选的数分钟窗口内 keep 失效，isolate 拒判（0 匹配），runner 已记 producer failed。不是单条噪音，是 09-18 resolve 修法未覆盖的“隔离中途翻牌”竞态。
- 未做 NotebookLM 生成/上传/交付/PKM/Issue/Daily Check-in/网站动作。浏览器已关，无残留。证据：`runs/2026-09-27T0003-manual/`（report.json、browser-readiness.json）及两条 `2026-09-27T004*-item-*/`。
- 下一步待無涘定：修 runner（keep 双身份：video-id + catalog 标题，隔离全程重判）并验证后再跑批，或收批留待明日；两条 failed 不自动重跑。

## 0003 收集端：长期本空白渲染 + 并发自动化浏览器，未领取候选

- preflight 成功为 `ready_to_claim`：目录候选 2454、选中 10、当日已 claim 0、剩余 10；首条 `youtube-iVBCBcEANBc`；未改写 ledger。
- 浏览器就绪是 `unavailable`：09-25 残留的隔离 Chrome（CDP 9222）长期本只剩空白页（仅头像），已按 profile  Kill 残留自动化 Chrome（未动用户主 Chrome）；重启动被 profile 锁拒绝，发现并发自动化 Chrome（node launch.cjs PPID 1，Chrome 端口 9223，同 profile 同长期本，00:07:31 启动，非本轮作业），未触碰。
- 只读探针（未导航、未点击）：并发浏览器标签页 URL 确为长期本，但截图同样空白零内容；来源面板与 Studio 均不可验证。curl 直连落点与既往一致（notebooklm.google.com→301，notebook 链接→302 登录）。
- 本轮 attempted 0 / ready 0 / remote_delivered 0 / failed 0 / skipped 10 / remaining 10；未 claim、未调用 NotebookLM、未上传或交付，也未写 PKM、建 Issue、触发 Daily Check-in 或发布网站。
- 停止原因：`browser-notebook-access`，记 `result: BLOCKED`。证据：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-27T0003-manual/`（preflight.json、browser-readiness.json、report.json）。
- 下一步待無涘定：①确认并发浏览器归属（是否另一会话正在跑批；并发 claim 会违反串行 1）；②查长期本空白渲染原因（登录态有效但应用零内容）；③按 skill 补批次授权确认后再 claim。

更新于 2026-09-25 · 记录者 codex

## 0731 收集端：CDP 探针失联，未领取候选

- preflight 成功为 `ready_to_claim`：目录候选 2454、选中 10、当日已 claim 0、剩余 10；未改写 ledger。
- 已使用长期 Notebook URL 与 `--disable-features=LocalNetworkAccessChecks` 启动隔离 Chrome；但 CDP 的 state、Studio、deck、chat 四项零配额探针全部返回 `fetch failed`，无法验证页面可编辑与 Studio 控件。
- 本轮 attempted 0 / ready 0 / remote_delivered 0 / failed 0 / skipped 10 / remaining 10；未 claim、未调用 NotebookLM、上传、交付、写 PKM、建 Issue 或触发 Daily Check-in。浏览器已关闭。
- 停止原因：`browser-notebook-access`。报告：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-25T073119+0800-automation/report.json`。下一轮先恢复并验证 CDP/长期 Notebook，再运行一次新的 preflight；不得将本轮候选静默领取。

更新于 2026-09-24T12:20:00+08:00 · 记录者 DSH agent

## 1218 收集端收官：3 条交付，deck 限流触发 quota_block 停止

决策：無涘（2026-09-20 常规批次默认执行授权：每日 ≤10 distinct claim、串行 1、自动重试 0、同服务、无付费） ｜ 记录：DSH agent ｜ 2026-09-24T12:20:00+08:00

- 上午 1130 的 `browser-notebook-access` 阻塞经無涘确认环境已恢复后重跑：隔离 Chrome 正常落到 `notebook.google.com`，长期本 `2ce16a4b…` 可编辑，Studio 126 卡、deck/chat 三探针全过。
- 本批 attempted 4 / **ready 3 / remote_delivered 3** / failed 1 / skipped 6；当日 claim 用 4（含失败 1）、**剩余 6 未动**；ledger 无遗留 generating。
- 交付：`youtube-eZfj7LEFT98`（SimCity 探索 → `2026-0924-1144-leadership-creative-direction.json`，导图 45 节点）、`youtube-63UOLVP4dYk`（Retro/Grade 复盘 → `2026-0924-1159-game-feel-feedback.json`，47 节点）、`youtube-lH7gL3ivgFA`（SpaceChem 复盘 → `2026-0924-1218-production-iteration.json`，62 节点）；导图均为全部展开 3 级折叠 0，三件皆后台导出 + sha256 回读一致，远端逐字节核对通过（一次推送成功）。
- 失败：`youtube-A7ejh3YUbac`（Mark of the Ninja）导入标题长驻 URL 占位、隔离无唯一匹配，记 per-candidate failed，不自动重跑。
- 第 5 条 `youtube-iVBCBcEANBc` 在 claim 前 deck 门被限流（“此内容将在几小时后生成”，`claim_consumed=false`，未写 ledger）→ 按 skill 记 `quota_block(deck)` 并停止当天剩余批次。
- 浏览器已关，无残留进程。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。证据：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-24T113000-retry2/`（preflight.json、browser-readiness.json、report.json）及各条目 `runs/2026-09-24T*-item-*/` 目录。
- 另：無涘指正——阻塞轮次应明确报失败而非写成正常完成；本轮起停止原因凡阻塞一律记 `result: FAILED/BLOCKED` 语义，本次成功记 `SUCCESS`。

更新于 2026-09-24T11:15:00+08:00 · 记录者 DSH agent

## 1130 收集端：CDP 已恢复但工作台仍不可写，未领取候选

- 只读 preflight 为 `ready_to_claim`：目录候选 2454、在列 10、当日已 claim 0、剩余 10；首条 `youtube-eZfj7LEFT98`；未改写 ledger。
- 浏览器就绪是 `unavailable`：带 `LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"` 的隔离 Chrome 能启动且 CDP `9222` 可达（Chrome/153.0.8010.53），但长期本直链与 `notebooklm.google.com/` 均停在 `https://notebook.google/?location=unsupported` 营销页（`Gemini Notebook`）；`nblm-studio-list` 报 `NO_PAGE_TARGET`，来源面板与 Studio 均不可验证。直连 curl 亦 `302 → https://notebooklm.google?location=unsupported`，非单纯 automation 匹配问题。
- 本轮 attempted 0 / ready 0 / remote_delivered 0 / failed 0 / skipped 10 / remaining 10；未 claim、未调用 NotebookLM、未上传或交付，也未写 PKM、建 Issue、触发 Daily Check-in 或发布网站。浏览器已关，无残留进程。
- 停止原因：`browser-notebook-access`。与今日 0732（CDP 失联）及 0823（旧本只读、同一 unsupported 落点）同源：当前无可写工作台。新增发现：全部步骤脚本硬匹配 `notebook.google.com`，而服务端现落点为 `notebook.google`/`notebooklm.google`；下一批前先评审域名迁移与可写本恢复，再做新的当日预检。
- 证据：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-24T113000-manual/`（preflight.json、browser-readiness.json、report.json）。

更新于 2026-09-24T07:34:13+08:00 · 记录者 codex

## 0732 收集端：CDP 启动后失联，未领取候选

- 只读 preflight 为 `ready_to_claim`：目录候选 2454、在列 10、当日已 claim 0、剩余 10；未重新预检或改写 ledger。
- 启动带既有 `--disable-features=LocalNetworkAccessChecks` 的隔离浏览器后曾记录 `BROWSER_UP`，但 CDP `9222` 随即不可连接；deck、chat 与 state 三个零配额探针均为 `fetch failed`。因此浏览器就绪是 `unavailable`，不能证明 NotebookLM 页面可编辑。
- 本轮 attempted 0 / ready 0 / remote_delivered 0 / failed 0 / skipped 10 / remaining 10；未 claim、未调用 NotebookLM、未上传或交付，也未写 PKM、建 Issue、触发 Daily Check-in 或发布网站。
- 停止原因：`browser-notebook-access`。证据与结构化报告：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-24T073229+0800-automation/`；下次先恢复并验证 CDP 浏览器通道，再做一次新的当日预检。

更新于 2026-09-23T12:10:00+08:00 · 记录者 DSH agent

## 1210 收集端收官：同名缺陷已修，3 条交付，deck 节流触发 quota_block 停止

决策：無涘（先修 runner 再跑批；常规批次默认执行授权：每日 ≤10 distinct claim、串行 1、自动重试 0、同服务、无付费） ｜ 记录：DSH agent ｜ 2026-09-23T12:10:00+08:00

- 修：`find_new_card`（基线 surplus 计数 + 未读优先 + 最年轻年龄）定位新卡并给出同名匹配序号，`wait_for_card` 回传 `(title, match_n)`，四件导出脚本支持 `--match-n`（默认 1，旧行为不变）。提交 `96171be`；全量单测 255 通过（+3 同名回归）；本机复演 0732 同名用例由 absent 转为 ready/match_n=1。
- 跑：preflight ready_to_claim（剩余 7）；浏览器可用（Studio 117 卡、deck/chat 可用）。attempted5 / **ready3 / remote_delivered3** / failed2 / skipped1；全日 claim 8/10；ledger **63 ready / 56 failed / 0 generating**。
- 交付：`youtube-UCtSk6wcMIo`（古墓丽影重启 → `2026-0923-1132-collaboration-teams.json`，blob `699afca`）、`youtube-vrxz3s0L8F8`（视觉小说叙事 → `2026-0923-1149-narrative-expression.json`）、`youtube-6uX6ye66NK0`（五大人格 → `2026-0923-1205-design-fundamentals.json`）；导图均为全部展开 3 级折叠 0（40/43/35 节点），三件皆后台导出 + sha256 回读一致。
- 首件首推被远端消费端 `pkm-index.json` 提交拒绝；合并后**只重跑交付脚本**（未重调 NotebookLM），远端 HEAD 一致。后两件一次推送成功。
- 失败：两条 isolate-source（`McIXKUujg8Y`、`nP5ypIUmpz0`）导入标题为 URL 占位、隔离匹配失败；同签名两次，疑似来源元数据未解析，非 runner 回归（同批另三条正常导入），计 per-candidate failed，不自动重跑。
- 第 6 条 `eZfj7LEFT98` deck 明确节流（几小时后生成，`claim_consumed=false`，未写 ledger）→ `quota_block(deck)` 停止当天；第 7 条未试。浏览器已关，无残留进程。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。
- 证据：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-23T1130-fixbatch/`（preflight.json、browser-readiness.json、batch-driver.log、report.json）及各条目 `runs/2026-09-23T*-item-*/` 目录。

## 1020 收集端检查：同名资产缺陷未修，未领取新候选

- preflight `ready_to_claim`（当日已 claim 3、剩余 7；在列 7 条，首条 `youtube-McIXKUujg8Y`）。本轮 attempted0 / ready0 / failed0 / skipped7；无 ledger 写、无浏览器启动、无上传交付、无 PKM/Issue/Daily Check-in/网站动作。
- 未领取原因：0732 批次 `artifact-identity` 缺陷仍未修——其后只有 docs 提交（`bf40666`），`automation/browser/cdp.cjs` 的差异是既有本地增强（clickxy/dlto），与 (icon,title) 去重无关。0732 定下的“先修复并验证资产唯一身份识别与精确导出，再继续新候选”仍有效；此时 claim 有同名错导出风险且消耗配额。
- ledger 账目沿用 0817 数据（60 ready / 54 failed），本次未动。证据在本机：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-23T1020-check/`（preflight.json、report.json）。
- 下一步待無涘定：修 runner（新身份信号+回归验证）后再跑批，或另行安排；三条既有 failed 不自动重跑。

## 0817 每日生产：内容校验拒绝两条，同名资产识别缺陷停止批次

决策：無涘（每日≤10次、串行1、自动重试0的既有范围授权） ｜ 记录：Codex ｜ 2026-09-23T08:16:51.419772+08:00

- preflight ready_to_claim，初始claimed0，候选10；浏览器、来源/Studio与deck入口可用，无遗留generating。复用长期Notebook，使用既有viewer兼容参数。
- attempted3 / ready0 / remote_delivered0 / failed3 / skipped7 / remaining_today7；运行级失败1。停止原因是共享资产识别缺陷，未确认配额耗尽。
- youtube-oG83i_ZvDYE：总结将讲者未见负评扩写成100%好评；信息图写禁用实时着色，而来源明确说明实时光照；content-validation拒绝上传。导图36节点/3级/折叠0，三资产已导出但不是可交付结果。
- youtube-p-8eNkUCvnw：总结合并350总数与250动画/两周，信息图又把250/两周错归给Rayman角色；原文谈Teensy。content-validation拒绝上传。导图37节点/3级/折叠0，三资产已后台导出。
- youtube-iNEe3KhMvXM：新旧两张导图同名，runner以(icon,title)去重而忽略新卡；本地调用classify_cards复现absent。停止当前runner，再用producer fail记录artifact-identity。新信息图/导图已出现，演示文稿最后仍在生成；没有导出/上传或重新生成。
- ledger回读 {'ready': 60, 'failed': 54}，无generating。没有ready发布、历史补交、PKM/Issue/Daily Check-in/网站动作。未修改生产代码和既有脏文件。
- 下一步先修复并验证资产唯一身份识别与精确导出，再继续新候选；三条failed不自动重跑。原始预检、报告、同名卡复現及私有内容证据只保存在本机：/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-23T073210-automation。

session 01a0cb75-f3c9-77f0-b71c-bc282af014dd
trace-user-count: 1
原始对话：dialogues/2026-0923.md「0732 （未分类）」；本机trace已保留本次用户原文，不复制私有正文到Git。


## 1200 收集端收官：解析器已修，2 条交付，deck 节流触发 quota_block 停止

决策：無涘（2026-09-20 常规批次默认执行授权：每日 ≤10 distinct claim、串行 1、自动重试 0、同服务、无付费） ｜ 记录：DSH agent ｜ 2026-09-22T11:40:00+08:00

- 先修后跑：0756 停批根因（splitter 只认“来源边界：”）已修——精确匹配优先 + 全行标题回退，5 本地用例验证；未动 ledger、未重试旧 failed。
- preflight ready_to_claim（剩余7）；浏览器可用，零配额 viewer 探针 MINDMAP_OK。证据 `runs/2026-09-22T1200-manual/`。
- attempted5 / **ready2 / remote_delivered2** / failed3 / skipped2 / remaining_today2；全日 claim 8/10；ledger **60 ready / 51 failed / 0 generating**。
- 交付：`youtube-pXGWJRV1Zoc`（Dead Space UI，导图 52 节点，blob `dc6a83a3`）、`youtube-wt2yYnBRD3U`（Journey 沙渲染，30 节点，blob `891f600f`）；皆 contract v2、全部展开 3 级折叠 0、sha256 回读一致。item3 首推被远端超前拒绝，合并后只重跑交付脚本，未重调 NotebookLM。
- 失败：两条 import-source 标题不匹配（同 URL，catalog 短标题 vs 完整导入标题，疑似匹配过严，待修，未中途改代码；不自动重跑）；一条 generation 信息图卡片明确失败。
- 第 6 条 deck 明确节流（几小时后生成，`claim_consumed=false`）→ `quota_block(deck)` 停止当天；浏览器已关，无残留进程。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。
- 下一步：核查 import-source 模糊匹配阈值（两条证据在 item report.json）；明日按常规批次继续（`youtube-oG83i_ZvDYE` 起）。

## 0756 每日生产：三条失败，摘要解析器误报后停批

决策：無涘（每日最多10次、串行1、自动重试0的既有授权） ｜ 记录：Codex ｜ 2026-09-22T07:57:14.595397+08:00

- preflight ready_to_claim，初始claimed0、候选10。浏览器/来源/Studio/deck可用；启动沿用已验证的LocalNetworkAccessChecks兼容参数。开始和结束均无遗留生成中ledger条目。
- attempted3 / ready0 / remote_delivered0 / failed3 / skipped7 / remaining_today7；运行级失败1。未确认配额耗尽。
- youtube-yXDEUs-RAeI / run-20260922073401-88310：导入URL行出现source error状态，未提供可选来源，isolate-source失败；未生成资产。
- youtube-a2oREGSkFgM / run-20260922073628-89292：总结、三资产已生成并后台导出；导图查看器全部展开，31节点、3级、折叠0；PPTX13页CRC通过。但信息图具体18th C.年代在当前来源中无支持，content-validation拒绝上传，producer已记failed。文件保留本机，不作为ready或交付。
- youtube-Hzt5TnynTrM / run-20260922075125-94397：来源隔离成功，回答实际有独立“来源边界”标题；共享splitter只接受“来源边界：”，误判缺失而summary失败。纯本地对照只补冒号即可拆分，证据splitter-reproduction.json；没有生产重试、没有修改代码。为避免共享缺陷继续消耗claim停止后续7条，下一步修复/验证解析器。旧failed不自动重跑。
- ledger结束58 ready / 48 failed / 0 generating；本轮无上传、ready、单文件交付或历史补交，无PKM/Issue/Daily Check-in/网站发布。
- 本机证据：/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-22T073237-automation/preflight.json、report.json、item-1..3/report.json、splitter-reproduction.json。私有正文与资产仅在本机运行目录，不入Git。运行约24分钟。

session 01a0c650-010b-74c3-b3ca-cf64b979c8aa
trace-user-count: 1
原始对话：dialogues/2026-0922.md「0732 （未分类）」；该文件已由本机trace采集保留用户原文。本节是本轮实际结果摘要。

## 1120 收集端收官：2 条交付，deck 节流触发 quota_block 停止

决策：無涘（2026-09-20 常规批次默认执行授权） ｜ 记录：DSH agent

- 本批 attempted 2 / **ready 2 / remote_delivered 2** / failed 0；第 3 条 deck-available 明确节流（“此内容将在几小时后生成”，`claim_consumed=false`），按 skill 记 `quota_block(deck)` 并停止当天剩余批次。全日 claim 3/10（早 1 failed + 本批 2），剩余 7 未动；ledger 早晚两条 failed 均不自动重跑。
- 交付：`youtube-8dinUbg2h70`（Braid 回溯 → `2026-0921-1044-level-spatial-design.json`，导图 47 节点）、`youtube-DVMs5_B611E`（Sims 3 个性 → `2026-0921-1101-research-player-experience.json`，39 节点）；导图均为全部展开 3 级、折叠 0，两件皆页面资产后台路径 + sha256 回读一致，远端 blob 逐字节核对通过。
- 两次首推被远端 `pkm-index.json`（消费端自有改动，零文件重叠）拒绝；合并远端后**只重跑交付脚本**（脚本识别已提交、直接 push + 回读 blob），未重调 NotebookLM，未动消费端工作区无关脏文件。
- 早 07:33 viewer 阻断根因确认：启动漏了 `LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"`（运维回归）；带 flag 重启 + 零配额旧卡探针 `MINDMAP_OK` 后恢复。浏览器已关，无残留 item/driver 进程。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。证据：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-21T0800-manual/`（preflight.json、browser-readiness.json、probe-artifacts/、batch-driver.log、report.json）及两条 `runs/2026-09-21T*-item-*/` 目录。

## 1030 收集端：viewer 根因找到并修复，剩余 9 条跑批中（勿另起 driver）

决策：無涘（2026-09-20 常规批次默认执行授权：每日 ≤10 distinct claim、串行 1、自动重试 0、同服务、无付费） ｜ 记录：DSH agent

- 早 07:33 那条 `failed(export)` 的根因是**运维回归，不是新缺陷**：启动自动化 Chrome 时漏了 `LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"`（09-14/09-15 两次验证过的绕开），viewer 帧被 `ERR_BLOCKED_BY_LOCAL_NETWORK_ACCESS_CHECKS` 挡住（仅 shim.html）。
- 本轮零配额修复验证：带 flag 重启 headless Chrome（长期 notebook `2ce16a4b…`，无登录墙，来源 41、deck/chat 均 available），用失败条现成导图卡做探针 → `MINDMAP_OK`（55 节点、全部展开、层级 3、PNG 2664x7199 已验签名）。未 claim、未动 ledger 失败条（`youtube-6ezc_4KapiM` 仍 failed，不自动重跑；其总结/信息图内容问题也未获上传批准）。
- preflight（10:2x，只读）`ready_to_claim`：当日已 claim 1、剩余 9，在列 9 条（`youtube-8dinUbg2h70`《Braid 回溯》起按目录顺序）。证据目录 `~/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-21T0800-manual/`（preflight.json、browser-readiness.json、probe-artifacts/、batch-driver.log）。
- **跑批中：`automation/run-notebooklm-batch.sh 9` 已启动（job bash-10），第 1 条 `youtube-8dinUbg2h70` 10:29 claim 并导入成功。同一时间只允许这一个 driver——启停前先确认无存活 `run-notebooklm-item` 进程（09-20 重启竞态烧掉 5 次 claim 的教训）。**
- 后续：跟进 driver 日志收尾（quota_block 即停、deck 节流只记不重试），收工后写最终报告 + sessions/dialogues 留痕 + git 备份；未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。

## 0748 每日生产：导图查看器被阻断，未交付

决策：無涘（既有每日最多 10 次、串行 1、自动重试 0 授权） ｜ 记录：Codex

- preflight ready_to_claim，候选 10、初始 claimed_today 0；长期 Notebook 来源/Studio 与 deck 入口可用，既有 ledger 无生成中条目。
- 本轮 attempted 1 / ready 0 / remote_delivered 0 / failed 1 / skipped 9 / remaining_today 9。不是无候选，也未确认配额耗尽。
- youtube-6ezc_4KapiM（Pop-Up Arcade）/ run-20260921073319-21354：单来源隔离后取得总结并生成三张资产卡；卡片均显示 1 个来源。信息图已后台导出，但导图 viewer 仅 shim.html，正文明确提示 public page 连接 local network 被拦截，SVG 0、Expand 控件不存在，无法证明全部展开；runner 已以 export 阶段记 failed。
- 内容抽查另发现：总结省略 IKEA 桌架损坏而将移动性迭代起因归为归还借用框体；信息图把本地多人缩窄为协作。内容未获上传批准；演示文稿只有完成卡片，未导出核验。
- 为避免共享 viewer 故障继续消耗 claim，停止其余 9 条。无重试、上传、ready、远端资源交付或历史补交；未写 PKM、建 Issue、触发 Daily Check-in。ledger 回读 {'ready': 56, 'failed': 45}。
- 证据：/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-21T073204-automation/preflight.json、report.json、item-1/report.json、viewer-failure.txt、viewer-failure.png。私有正文仅保留本机运行目录，不入 Git。
- 下一步先修复/验证查看器访问；本条 failed 不自动重跑。生产代码和既有未提交文件未修改。


## 1320 收集端收官：resume 3/3 交付，当日 10/10 用尽

- resume 批次（`runs/2026-09-20T1240-resume/`）attempted 3 / **ready 3 / remote_delivered 3** / failed 0；单 runner 全程 verified，1145 残留 suspect 卡未碰。远端 blob 三份独立回读一致（`152ef977` / `d27c058f` / `511dd0f`）。
- 交付：`youtube-9aOrz-CHIpE`（Turing Tantrums → `2026-0920-1247-game-feel-feedback.json`，导图 53 节点）、`youtube-jARbugWnrB0`（Disney 叙事 → `2026-0920-1302-narrative-expression.json`，56 节点）、`youtube-OIOitNx9RHI`（触屏触觉 → `2026-0920-1317-design-fundamentals.json`，52 节点）；导图均为全部展开 3 级、折叠 0，三件皆页面资产后台路径 + sha256 回读一致。
- 全日：claim 10/10 用尽（早 2 failed + 1145 竞态 5 failed + resume 3 ready）；ledger **56 ready / 44 failed / 0 generating**，账目闭合。竞态 5 条与早上 2 条均不自动重跑。
- 浏览器已关。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。消费端（Daily Check-in 每天最多选一条）自行处理，与生产端无关。

## 1140 收集端：总结嫌疑词校验已修复，待确认后跑批

- 修掉 0730 停批的根因：总结出现“辐射4”/“Fallout”即硬失败的规则改为“触发词只是嫌疑”——命中后向同一隔离单来源追问来源原句引文，有引文即通过，否认或回避才记 `summary` 失败。验证问答只留本机 item 目录，ledger 只记 verdict，不入仓库。
- `automation/run-notebooklm-item.py` 新增 `find_suspect_terms` / `suspect_evidence_verdict` / `ask_single_source` 与 `--suspect-verdict` 自测入口；总结主路径复用同一 ask/extract 通道。新增 `tests/lib/notebooklm-summary-guard.test.ts` 6 例（含 09-20 Darkest Dungeon 误报原文复现、否认优先、回避失败、无词直通）。全量单测 252 通过（原 246）。
- 09-20 两条 failed（`youtube-errqsFUApIk` 来源不可导入、`youtube-k4ETK1C1KNs` 误报）未自动重跑，无明确授权不调用 retry。
- preflight（11:29）`ready_to_claim`：当日已 claim 2、剩余 8，候选 8 条（`youtube-VIgHW4ddHLc` 起按目录顺序）。生产批次未启动：首次真实调用前按 skill 确认范围，浏览器当前已关闭。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。

## 1145 收集端：常规批次改为默认执行，仅异常再确认

决策：無涘 ｜ 记录：DSH agent ｜ 2026-09-20T11:45:00+08:00

- 用户批准跑满今日剩余 8 条，并授权：今后常规收集批次（每日 ≤10 distinct claim、串行 1、自动重试 0、同一 NotebookLM/PicGo/GitHub 服务、无付费操作）默认执行，不再逐批确认。
- 仍须先确认的异常：扩大数量/换服务或模型/重试与重跑 failed/任何付费操作、配额外的新增费用、偏离既有合同的新动作。
- 本轮即按此执行 8 条；09-20 两条既有 failed 仍不自动重跑（属需明确授权的重试）。

## 1240 收集端：一次重启竞态烧掉 5 次 claim，已止血并如实落账

- 1145 批次启动时，我先用 nohup 起 driver 又为改 supervised 而 kill——kill 只杀了 driver，其 item 进程存活并已 claim，随后 supervisd driver 又 claim 下一条：**两个 item 进程同驾一个浏览器**（12:29:32–12:32:43）。这是我的编排失误，不是 pipeline 缺陷。
- 后果：attempted 5 / ready 0 / failed 5 / 当日已用 7 / 剩余 3。`gDva` 在 isolate 失败（孤儿留 Bootcamp 单选，14 轮解不掉）、`Q5tyX` 在 summary 失败（composer 被争用）；孤儿 `VIgHW` 在争用下提交了信息图+导图（两卡 suspect，永不导出）；`HsmY`（summary 问到一半）、`VM7j`（claim 后数秒）被我 SIGKILL 止损。三条无 runner 记录的 claim 已用 producer fail 手工落账，原因如实写“restart race + 实际停在的阶段”。
- 止血确认：item/browser 进程零残留、driver 已停、浏览器健康（panel=true、78 卡、deck/chat available）。suspect 卡列入本批 report.json，永不导出。
- 五条 failed 不自动重跑（含被竞态污染的两条，需你明确授权才 retry）。残余 3 次 claim 按既有授权继续常规串行。
- 证据：`runs/2026-09-20T1145-batch/`（preflight.json、browser-readiness.json、batch-driver.log、report.json）。教训：下次启停 driver 前先 `ps` 确认 `run-notebooklm-item` 单实例。

决策：無涘 ｜ 记录：DSH agent ｜ 2026-09-20T11:45:00+08:00

- 用户批准跑满今日剩余 8 条，并授权：今后常规收集批次（每日 ≤10 distinct claim、串行 1、自动重试 0、同一 NotebookLM/PicGo/GitHub 服务、无付费操作）默认执行，不再逐批确认。
- 仍须先确认的异常：扩大数量/换服务或模型/重试与重跑 failed/任何付费操作、配额外的新增费用、偏离既有合同的新动作。
- 本轮即按此执行 8 条；09-20 两条既有 failed 仍不自动重跑（属需明确授权的重试）。

## 0730 每日生产：来源失败与总结误报，停止新领取

决策：無涘（每日最多 10 次 distinct claim、串行 1、自动重试 0） ｜ 记录：Codex ｜ 2026-09-20T07:40:04.446177+08:00

- preflight `ready_to_claim`，选中 10；长期 Notebook 浏览器和 deck 即时生成入口可用。
- 本轮 attempted 2 / ready 0 / remote_delivered 0 / failed 2 / skipped 8 / remaining_today 8。不是无候选，未确认配额耗尽。
- `youtube-errqsFUApIk` / `run-20260920073223-17236` 在 isolate-source 失败。回读来源错误说明为“无法导入此视频，也无法获取转写内容”；URL 卡片出现不代表来源可用。
- `youtube-k4ETK1C1KNs` / `run-20260920073447-17643` 完成单来源隔离和总结提问，脚本随后因总结含“辐射4”而记 summary failed。已打开该讲座 source viewer 确认原文确有 Fallout 4 示例；硬编码关键词匹配不能证明串源，这是已确认的校验器误报。其他总结断言尚未完整验收。
- 为避免校验器误报继续消耗 claim，停止其余 8 条。未修改生产代码，未自动重试；修复总结来源校验后再运行新候选。两条 failed 不得自动重跑。
- ledger 回读：53 ready / 39 failed / 0 generating；本轮未生成三项资产、上传、ready 发布或远端资源交付，未补交历史文件、写 PKM、建 Issue 或触发 Daily Check-in。
- 本机证据：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-20T073109-automation/report.json`、`preflight.json`、两条 item report、item-1/source-error.txt、item-2/content-check.json。私有来源正文不入仓库。

原始对话：dialogues/2026-0920.md（session 01a0bc01-e3bd-7242-b47b-0f186c0715b5；自动捕获已核对含本次用户原文与进度）。


## 1205 收集端：串行交付 3 条，deck 限流触发 quota_block 停止

决策：無涘（既有每日 10 次 claim、串行 1、自动重试 0；本批按预检顺序串行已确认） ｜ 记录：DSH agent ｜ 2026-09-19T12:05:00+0800

- attempted 4 / **ready 3 / remote_delivered 3** / failed 0（本批）；当日 claim 用 4（含早前 `youtube-hG9SzQxaCm8` failed(generation) 1）、**剩余 6 未动**；ledger 无遗留 generating。
- 交付：`youtube-58WUEtoAlSw`（Level Design in a Day → `2026-0919-1118-level-spatial-design.json`）、`youtube-38xLmlomvyE`（Galak-Z → `2026-0919-1133-game-feel-feedback.json`）、`youtube-Lu-RjxeDpU8`（Idle Games → `2026-0919-1149-balance-economy.json`）；导图全展开验证（3 级、折叠 0；35/51/65 节点），三件后台导出 + sha256 回读一致，远端 blob 逐字节一致。
- 条目 1 首次推送被远端 `a37376b`（仅改 `pkm-index.json`）拒绝；零文件重叠核对后合并（`4dffe06`），只重跑交付脚本成功，未重调 NotebookLM，未动消费端工作区无关脏文件。
- 第 4 条 `youtube-errqsFUApIk` 在 claim 前 deck-availability 门被限流（“此内容将在几小时后生成”，`claim_consumed=false`，未写 ledger）；只读重探针确认系统性，按 skill 记 `quota_block(deck)` 并停止当天剩余批次。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。证据：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-19T0000-collect/`（preflight.json、item-1…4.log、report.json）及各条目 `runs/2026-09-19T*-item-*/` 目录；摘要 `sessions/2026-0919-notebooklm-collect.md`；原始对话 `dialogues/2026-0919.md`。

## 1300 收集端：卡片观测、来源身份、隔离取名、deck 捕捉四处缺陷已修并交付 3 条

决策：無涘（既有每日 10 次 claim、串行 1、自动重试 0；另明确授权恢复 2 条 failed） ｜ 记录：DSH agent ｜ 2026-09-18T14:41:19+0800

- 修复四处导致生产停摆/白花 claim 的缺陷：①`wait_for_card` 认不出「生成中」行、也不处理面板冻结/空读（09-17 卡片观测问题）；②`title_matches` 只比 token 重合度，GDC 同模板标题会误匹配（09-18 早上 Codex 停批的原因）；③隔离用的来源名取自导入时刻，元数据解析后名字已变（`youtube-lnnsDi7Sxq0` 14:25 失败原因）；④`nblm-capture-deck.cjs` 取了第一个下载事件，拿到的是缩略图而不是 PPTX。
- 每条都配了回归测试（`--wait-plan` / `--identity-check` / `--isolate-name` / capture 事件选择），全量单测 246 通过、`astro check` 0 错。
- 交付 3 条并远端逐字节核对：`youtube-NW4b6gP9_VY`（珠峰 VR，09-17）、`youtube-0zfm5_YqzYw`（独立游戏共享空间，恢复）、`youtube-mnIsv2ps31U`（Stugan，09-18）。内容验收拦下 2 处（信息图杜撰照片张数、总结把 16,000 美元统称押金并加加强词），重生成/重问后通过。
- `youtube-lnnsDi7Sxq0`（Ultima Online）恢复运行中：来源身份与隔离取名修复后已正常生成，三条产物已提交，待演示文稿与内容验收。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。证据：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-17T1030-collect/`；机制见 `automation/browser/README.md` 09-17/09-18 两节。

## 1540 收集端现状：3 条已交付，Ultima Online 内容通过但卡在上传体积上限

更新于 2026-09-18T15:50:17+0800 · 记录者 DSH agent

- 已交付（远端 blob 逐字节核对）：`youtube-NW4b6gP9_VY`、`youtube-0zfm5_YqzWw`、`youtube-mnIsv2ps31U`。ledger 50 ready / 36 failed / 0 generating。
- `youtube-lnnsDi7Sxq0`（Ultima Online）：三件产物已生成并**通过内容验收**（三轮来源原句核对；第一轮两个“未出现”经定向复核确认来源确有原句），但 21,883,508 B 的演示文稿被 PicGo 的 GitHub contents API 以 400 拒绝（同日 17.2 MB 与 20.55 MB 的 deck 均可上传），故按 `failed(upload)` 留痕、未发布。换用能传更大文件的上传方式后，用 `finish-notebooklm-item.py --reuse-artifacts` 只需再开一张票即可补完，不必重新生成。
- 本段修掉的缺陷（均已加回归）：卡片观测（生成中行识别、面板冻结/空读刷新、严格读取）、来源身份（token 重合 + 字符相似度 ≥0.75）、隔离取名（隔离前按当前来源列表现算）、deck 捕捉（优先取 `.pptx` 文件的下载事件）。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。

## 0738 NotebookLM 每日生产：来源身份误匹配，已停止

决策：無涘（既有每日 10 次上限、串行 1、自动重试 0 授权） ｜ 记录：Codex ｜ 2026-09-18T10:09:00.609192+08:00

- preflight ready_to_claim，初始 claimed_today 0，候选 10；浏览器已登录、来源/Studio 可读、存在启用的对话输入框、deck 可立即生成。ledger 无遗留 generating。
- attempted 1 / ready 0 / remote_delivered 0 / failed 1 / skipped 9 / remaining_today 9；run_failed 1。NotebookLM 总结与资产生成请求 0。
- youtube-lnnsDi7Sxq0 / run-20260918100021-62538：候选 Classic Game Postmortem: Ultima Online 被现有 source_identity_ok 错误匹配为 Classic Game Postmortem: 'Star Wars Galaxies'，在来源隔离阶段终止运行器及其子进程，并通过 producer fail 留痕。
- 本地直接调用 --identity-check 复现返回 true；候选 5 个有效词中共同模板词 classic/game/postmortem 占 3 个，恰好达到 0.6 阈值。标题词重叠不能证明来源身份。系统性缺陷未修复，本批停止，不继续消耗 claim。
- 未重试失败条目、上传、写 ready、资源远端交付、补交历史、写 PKM、建 Issue 或触发 Daily Check-in。现有浏览器由更早会话启动，未关闭；工作区已有未提交适配器改动，未覆盖或混入本轮提交。
- 证据：/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-18T0738-automation/preflight.json、studio.json、item-1.log、report.json。后续先修正并验证来源身份校验，再恢复新的普通候选；本条 failed 不得自动重跑。

session 01a0b1bc-752d-79a0-815e-36839a205fb4
trace-user-count: 1

原始对话：dialogues/2026-0918.md「0738 NotebookLM 每日生产」。

## 0732 NotebookLM 每日生产：卡片读取不一致

决策：無涘（既有每日最多 10 次、串行 1、自动重试 0 授权） ｜ 记录：Codex ｜ 2026-09-17T08:03:42.708102+08:00

- preflight ready_to_claim，初始 claimed_today 0、候选 10；长期 Notebook 来源、Studio、可编辑对话框及 deck 即时生成均可用；无遗留 generating。
- 本轮 attempted 1 / ready 0 / remote_delivered 0 / failed 1 / skipped 9 / remaining_today 9；run_failed 1。当前 ledger 47 ready / 36 failed / 0 generating。
- youtube-0zfm5_YqzWw / run-20260917073819-96254：单来源导入和隔离完成，总结 2486 字、边界 325 字，三类资产提交。运行器等待 900 秒后报告未出现信息图，producer 已记录 failed(generation)。
- 失败后 Studio 复查显示本条三张完成卡片；同一 studio_cards/parser 现场读取 56 张并可正确解析前三张。根因尚未确认，不能把此前读取失败解释为服务端没有产物。停止进一步 claim，以免同类观测问题重复消耗次数；未确认配额耗尽。
- 生成总结另有待核事实口径：将房东入场款统称押金、对反馈效果加上强程度表述；尚未验收。原始来源片段及生成正文仅留本机，未上传或纳入仓库。
- 未导出、上传、ready 发布、远端资源交付、重跑失败、补交历史、写 PKM、建 Issue 或触发 Daily Check-in。已有卡片不是交付证明；失败条目的后续恢复须遵守显式授权规则。
- 原始 preflight、item-1/report.json、studio-after-failure.json 和总报告：/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-17T073235-automation。后续先定位等待期间的卡片观测差异，再恢复生产。

session 01a0ac90-2785-7440-9095-4b17ba2ca942
trace-user-count: 1

原始对话：dialogues/2026-0917.md「0732 NotebookLM 每日生产」。

## 资源生产最新：2026-09-16 带上内容验收门，交付 3 条、拦下 1 条

决策：無涘（既有连续跑批授权：每日最多 10 次 distinct claim、串行 1、自动重试 0；未扩大范围） ｜ 记录：DSH agent

- preflight `ready_to_claim`（2454 候选、在列 9、当日已 claim 1、剩余 9）。本轮 attempted 4 / **ready 3 / remote_delivered 3** / failed 1；当日 claim 用 5、**剩余 5 未动**；ledger 47 ready / 35 failed / 0 generating。
- 交付：`youtube-oCwQtZcLrVs`（Astroneer 合成系统 → `2026-0916-1120-systems-mechanics.json`）、`youtube-djJO1XSOwuI`（星球大战 Galaxies 复盘 → `2026-0916-1254-criticism-values-history.json`）、`youtube-Mrr4lNF7-OU`（游戏产出项目实证研究 → `2026-0916-1356-criticism-values-history.json`）；三件产物上传后 sha256 回读一致、远端 blob 逐字节一致，deck 全走页面网络栈。
- **每条都在上传前做内容验收**（沿用早上 Codex 的门）：用 NotebookLM 对话索取来源原句核对统计数字/人名/机制，并目视信息图、导图与抽查 deck。验收记录写在各 item 目录 `content-review.json`。
- **验收拦下 1 条**：`youtube-Xv5EtQHZCnI`（技术美术与 VR 渲染）总结写「GPU 单帧预算约 15 毫秒」，而来源唯一表述是 "about 50 milliseconds Budget on GPU"，二次追问确认全篇无 15ms；60fps 单帧约 16.7ms 使 50ms 不可能，最可能是转写 fifteen→fifty，但那是推断不是来源事实，按合同记 `failed(content-validation)`、未上传未发布（产物留在 notebook，授权后重跑只需重生成总结）。
- **新增 claim 前对话闸门** `automation/browser/nblm-chat-available.cjs`：对话被 AI 用量限额挡住时总结阶段必然做不完，而限额只在提问时才暴露；探针只读页面、发 0 个问题，只在明确限额文案时阻断。本轮条目 2 因此在验收门等待额度恢复约 70 分钟，未浪费 claim。提交 `949caa3` 已推送；234 单测通过、`astro check` 106 文件 0 错误。
- 交付通道一次失败并已修复：条目 1 推送被拒（消费端仓库被别的进程推了新提交），核对零文件重叠后合并、单独重跑交付脚本、远端 blob 回读一致；未重新调用 NotebookLM。
- **复核方法的前提**：向 notebook 索取来源引句前必须重新隔离为单一来源（页面重载会把勾选重置为全选），否则回答会混入别的来源原句；隔离脚本打印的 `ISOLATED:` 名可作确认。
- 未重试任何既有 failed；未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。证据：`runs/2026-09-16T1024-collect2/item-1…item-4/`；摘要 `sessions/2026-0916-notebooklm-reviewed-batch.md`；原始对话 `dialogues/2026-0916-notebooklm-automation.md`。

## 0732 NotebookLM 每日自动化：内容验收失败（2026-09-16）

决策：無涘（既有自动化范围授权） ｜ 记录：Codex ｜ 2026-09-16T07:56:34.889399+08:00

- preflight ready_to_claim，选出 10 条；今日初始 claim 0。复用长期 Notebook，已验证来源/Studio/编辑可用、没有遗留 generating；生成前后 deck 均提供立即生成，未确认配额耗尽。
- attempted 1 / ready 0 / remote_delivered 0 / failed 1 / skipped 9 / remaining_today 9。youtube-NpkLUoIgcXQ，run-20260916073357-77822，已由 producer fail 留痕。
- 总结与三类资产生成并导出；信息图 5,230,307B，导图 861,772B，PPTX 23,205,293B / 14 slides / ZIP CRC 通过。deck 使用页面网络栈取字节。文件存在与容器通过不等于内容合格。
- 内容验收失败：原来源说明 1.5 年是按每周 35 小时折算的开发工时（实际平均每周约 10 小时）；总结却把该数用于 65 万销量的统计期间，deck 第 2 页也遗漏折算条件。信息图人名亦无法从含识别错误的字幕确认。私有正文/资产仅保留本机，不纳入仓库。
- 上传前人工验收门拦下本条：上传 0、ready 0、交付 0。导图导出图已目视检查，但未补齐独立 live viewer 全展开验收，不声称完整通过。停止本轮属于内容质量检查决定，不是账号配额阻断；未重试、补交历史、写 PKM 或触发 Daily Check-in。
- 本机报告：/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-16T0732-automation/report.json；内容证据 item-1/content-validation.json。现有未提交历史记录及 cdp.cjs 改动不纳入本次提交。
- 下一步：新批次仍使用 preflight 新候选；本条 failed 不自动重试。建议后续强化来源事实与资产内容验收，特别是工时口径及未经证实的玩家效果。


## 资源生产最新：2026-09-15 演示文稿改走页面网络栈，交付 2 条后止于节流

决策：無涘（既有连续跑批授权：每日最多 10 次 distinct claim、串行 1、自动重试 0；未扩大范围） ｜ 记录：DSH agent

- preflight `ready_to_claim`（2454 候选、在列 8、当日已 claim 2、剩余 8）。本轮 attempted 4 / ready 2 / remote_delivered 2 / failed 2 / skipped 0，另 1 次在 claim 前被闸门拦下（0 消耗）。当日 claim 用 6，**剩余 4 未动**。
- 交付：`youtube-aX8f1lE09uY`（Albion Online 经济平衡 → `2026-0915-1213-balance-economy.json`）、`youtube-o2C4z_apu2I`（Offworld Trading Company → `2026-0915-1228-systems-mechanics.json`）；三件产物上传后 sha256 回读一致、远端 blob 逐字节一致。
- **修掉早上两条阻断**：①导图 viewer 的 `ERR_BLOCKED_BY_LOCAL_NETWORK_ACCESS_CHECKS` 以 `LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"` 启动即恢复，用现成旧卡做零配额探针得 `MINDMAP_OK`（49 内容节点、折叠 0、层级 3）；②演示文稿下载控件当天连崩 5 次（停滞 0/16,685/16,686/31,408/39,985 B，有头无头都复现，含 09-14 刚成功下过的旧卡），而本机 6,000,000 B 下载完整成功 → 坏的是那条资产传输，不是下载机制。新增 `automation/browser/nblm-capture-deck.cjs` 改走页面网络栈取字节（实测 17,526,368 B、两次 sha256 一致、`unzip -t` 零错误）。
- 流水线三处修正：deck 先页面路径、失败才回退下载控件并在 `export_note` 记录实际路径；claim 前先跑 `nblm-studio-list.cjs` 归位 Studio 面板（上一条留下的查看器会让闸门报假 `unavailable`，11:21 实测把整批停在 claim 之前）；卡片上限 1200→2700s，错误卡片与"提交时无生成按钮"两处改为带真实原因失败。
- **停止原因＝演示文稿账号级容量节流**（「此内容将在几小时后生成」）：12:29 闸门仍 available，12:32 提交已不可用，同一 item 内翻转；按 skill 记 `quota_block` 语义并停止当天剩余批次，未再消耗 claim。不是无候选、不是通道失败、不是浏览器不可用。
- 失败 2 条都与 deck 有关且**不是内容失败**：`youtube-gd_Qe9uATA`（deck 服务端「未能生成演示文稿」）、`youtube-IiDPa50bgNg`（deck 节流）。ledger 44 ready / 33 failed / 0 generating。
- 未重试任何既有 failed（skill 要求显式授权，含早上两条与本轮两条）；未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。
- 验证：234 单测通过（新增 `tests/lib/notebooklm-deck-capture.test.ts` 3 例）；`astro check` 106 文件 0 错误。证据：`runs/2026-09-15T115158-item-aX8f1lE09uY/` 等；摘要 `sessions/2026-0915-notebooklm-deck-capture-fix.md`；原始对话 `dialogues/2026-0915-notebooklm-automation.md`。

## 当前状态：Innovation Atlas 全量主张复核已上线

- runtime `dfe63a33a9b971b1efa2518275b69eb7c6ffef40` 经 [Pages run34708564937](https://github.com/PlayWithExperiences/Learn-About-Games/actions/runs/34708564937) 成功部署。云端219单测、159 Chromium通过（4条件跳过），157页。上一轮因README旧计数失败、没有部署；已修复并由此成功run收口。
- 已逐项复核现有195对象、160关系与172原证据（168原URL），补26材料，现为195/160/198。42对象、56关系补证或勘误；95关系直接来源支持、65历史综合。复核完成不等于所有历史影响都可证实。
- 补正VF→Tekken、Portal→Monument Valley、TF→TF2、VF2→VF4、MUD经AberMUD到Diku及Ultima→DQ的引用与范围；保留Magic/Dominion作者明确的反例。19条编辑比较撤去因果箭头，且观察关系徽标与其方向一致。
- 修正MazeWar1973/74、BrownBox1967–68、队伍RPG1981Wizardry、DuneII揭图与HalfLife叙事。GDC摘要/元数据不冒充完整演讲；版本、早期体验、更新日期与最早发明分开。
- 5组直接影响仍证据不足，保留已核对机制的无向比较；4原来源入口无法直接读取，但相应主张已有可读替代论证，限制逐项保留，不写成“没有影响”。
- 本地图谱检查合并76通过/20设备条件跳过，项目说明另2设备通过。CUA本地390px核验与线上回读确认；临时视口已复原。
- live总览与精确网络各195对象、精确证据索引198；新来源/关系ID、观察关联标签和README198均生效。线上从1981队伍观察跳到Wizardry成功，原版与重制边界仍可读。
- 逐项核查：docs/research/2026-09-13-atlas-full-verification.md / .json；发布回执：evidence/2026-0913-atlas-full-verification-publication.json。原始请求与过程：sessions/2026-0913-atlas-full-verification.md。

范围为当前目录全部主张，不是穷举全部游戏、地区或潜在配对。NotebookLM资源生产及其他未提交历史记录与此独立；本次只提交Atlas相关改动。后续直接推进授权持续有效，没有新增付费服务。

## 资源生产最新：2026-09-15 每日自动化阻断

决策：無涘（既有自动化范围授权） ｜ 记录：Codex ｜ 2026-09-15T07:49:42.674247+08:00

- preflight ready_to_claim；初始今日 claim 0、候选 10。当前浏览器来源/Studio/编辑可用，演示文稿闸门 available。
- 本轮 attempted 2 / ready 0 / remote_delivered 0 / failed 2 / skipped 8 / remaining_today 8；停止原因是思维导图 viewer 被 Chrome 本地网络访问检查阻断，不是配额耗尽或无候选。
- 第一条 youtube-buofGNw88rc 在 isolate-source 失败：标题已出现而 checkbox 尚未渲染。后续回读证明 checkbox 出现。增加最长 60 秒就绪等待；真实 12 来源隔离成功，第二条导入隔离通过；10 项针对性测试通过，astro check 104 文件 0 错误/警告。
- 第二条 youtube-apfNODay1_s 总结与三类卡片生成完成（均 1 来源），仅信息图成功导出。思维导图只出现 shim.html，页面明确显示本地网络连接被阻断，svg=false / expand=false；无法证明全部展开，producer 已记 failed。未改变浏览器安全设置，未继续消耗后续 claim。
- 信息图另有待核对内容：将总结中的既有 20% 预算消耗写成节省 20% 成本；未通过内容验收。总结与资产均保留本机，未上传或发布 ready。
- ledger 当前 {'ready': 42, 'failed': 31}。无遗留 generating。没有重试、历史补交、PKM 写入或 Daily Check-in 触发。
- 本机原始预检、单条错误与报告：/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-15T0730-automation/preflight.json、item-1/report.json、item-2/report.json、viewer-failure.json、report.json。修复仅涉及来源等待与回归测试；既有其他改动未纳入。

原始对话：dialogues/2026-0915.md「0732 NotebookLM 每日生产：2 次失败，来源就绪等待已修复」

## 上一工作段：下载修复已验证并交付 4 条


决策：無涘（既有连续跑批授权） ｜ 记录：DSH agent

- 2026-09-14T19:01–20:30+08:00：**复核 Codex 的修复，结论是他对、我先前错**。正解是 `chromiumSandbox: true`——Playwright 1.62.1 会默认再注入 `--no-sandbox`，我上次只从 `args` 删除并没有真正去掉它。实测演示文稿一次导出成功 18,559,684 B，SHA-256 `ffe24bbf…` 与 Codex 那份逐字节一致。**先前"仓库修不了、根因在 TUN/MTU"的结论已推翻并更正**（错在只验证传参意图，未验证 Playwright 实际传了什么）。
- **交付 4 条**，每条三件产物齐备、上传后逐个回读 sha256 一致、远端 blob 比对通过：`youtube-K_H6Bl4_qH0`（`2026-0914-1906-narrative-expression.json`）、`youtube-Vre9qqoEBpE`（`2026-0914-2022-design-fundamentals.json`）、`youtube--skDiuvH56E`（`2026-0914-2026-playtesting.json`）、`youtube-pa6fsPMqAmU`（`2026-0914-2028-research-player-experience.json`）。ledger **42 ready / 29 failed / 0 generating**，当日 10 次 claim 用尽。
- **修掉两个会把成功记成失败的缺陷**：①未读徽标 `未读` 被 `\w+` 并进图标（`\w` 不匹配中日韩字符），刚生成的未读卡片永远匹配不上 `ICON`，第 1、2 条因此白等 1200 秒并各花 1 次 claim——两条产物其实都已生成，本轮用既有产物补收尾、未重新生成；②deck 闸门导出后采样一次即报"按钮不可达"，实测数秒后即可用，已改为轮询。均加回归测试：**229 单测通过**、`astro check` 0 错。
- 交付通道另修一次分叉：AI-Life-Mentor `main` 与远端各有独立提交（远端 briefings、本地资源文件＋健康快照），**零文件重叠**，合并推送后逐条比对 blob，4 条全部一致。
- 批次第 4 条预检命中**真实的演示文稿容量节流**（「此内容将在几小时后生成」），claim 前闸门拦住，**未浪费 claim**。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。
- 证据：`runs/2026-09-14T190455-item-K_H6Bl4_qH0/` 等；摘要 `sessions/2026-0914-notebooklm-four-delivered.md`；原始对话 `dialogues/2026-0914-notebooklm-automation.md`「2030 复核 Codex 修复并交付 4 条」。


## 1805 下载修复复核（2026-09-14）

决策：無涘（要求检查并修复采集流程） ｜ 记录：Codex

- **已修复并实测通过**：旧改动只删 `args` 中的 `--no-sandbox`，但 Playwright 1.62.1 默认又加入它。现在通过 `chromiumSandbox: process.env.LAG_NO_SANDBOX !== '1'` 在实际 API 边界启用沙箱；运行中的 Chrome 参数已确认不含该开关。
- 同一长期 notebook、同一卡片 The Long Dark Narrative Blueprint，默认 `nblm-export-deck.cjs` 单次导出成功：18,559,684 B，14 slides / 14 media，ZIP CRC 与全部 slide XML 解析通过，Chrome 下载后仍可达。SHA-256 `ffe24bbfd481de6696b77e6c747031b039cacfcbfe50d1ffb34bf77e44b14437`。
- **更正旧结论**：“仓库修不了、必须调 TUN/MTU”证据不足，已被本次成功下载反驳。本次未改系统网络；沿用既有 viewer 的 LocalNetworkAccessChecks 绕开配置。不能由一次成功断言所有网络条件均无问题，也不能把旧实验视为已排除未被隔离的因素。
- 新增两项入口回归测试，直接执行真实 launch.cjs 并检查传给 Playwright 的选项，覆盖默认启用及显式禁用；已通过。
- 修复验证未 claim/retry、生成、上传、publish 或远端交付，既有 failed 未伪改为 ready。下载已保存在本机 `notebooklm-daily/runs/2026-09-14T1805-sandbox-fix/`，可供后续恢复验收；本次完成的是下载缺陷修复，不是生产交付。
- 本机证据：上述目录 report.json；完整 PPTX 留在同目录，不提交私人生成材料。

以下为早期状态，下载阻断与 TUN 根因判断已由上述复核更正。

## 1342 自动化：隔离缺陷已修，卡在演示文稿下载

决策：無涘（既有连续跑批授权） ｜ 记录：DSH agent

- 2026-09-14T11:42–13:42+08:00：预检 ready_to_claim（2454 候选、在列 9、当日已 claim 1、剩余 9）。本轮 **attempted 1 / ready 0 / remote_delivered 0 / failed 1 / skipped 0**，当日 claim 用 2，**剩余 7 未动**。
- **早上 07:34 的阻断已修**：`nblm-isolate-source.cjs` 的 `pass < 6` 是硬编码上限，8 来源的 notebook 需 7 轮才能取消 7 个非目标来源，第 7 个（Hitman）从未被点到。现改为按实测框数推导轮数、目标名**全名精确匹配**（原来传 28 字符片段，同前缀卡片会认错、未解析的 URL 卡会全部撞成同一段）、匹配数不为 1 时拒绝执行。实测 8 来源 7 轮完成隔离；同类缺陷在 `nblm-set-sources.cjs` 一并修正。
- **产物卡片曾被 UI 冻结误导**：三张卡连续 80+ 分钟显示「正在生成」，刷新后立刻显示真实标题（产物一小时前已完成）。`wait_for_card` 超时文案改为如实描述，并支持 `LAG_CARD_TIMEOUT_SEC`。
- 已生成并校验：总结 6,167 B＋边界 813 B；信息图 5,810,545 B / 2752×1536；思维导图 851,452 B / 2664×4896（折叠 0、层级 3、渲染稳定）。**停止原因＝演示文稿下载阻断**：PPTX 与 PDF 两条路径都在约 44–45 KB 处停滞，且该下载稳定导致自动化 Chrome 崩溃（本轮 5 次）；下载 host 与工作正常的图片导出相同，故非域问题。已排除节流、来源与卡片误读。演示文稿为三件必填之一，故按合同记 `failed`（阶段 deck-export），未写任何 ready/partial；产物与总结留在 notebook 与磁盘，环境修好后只需补导出与交付。
- 环境发现（已绕开）：viewer 帧报 `ERR_BLOCKED_BY_LOCAL_NETWORK_ACCESS_CHECKS`（代理把 `*.scf.usercontent.goog` 解析成 fake-IP 198.18.5.x），`launch.cjs` 新增 `LAG_CHROME_ARGS` 透传，加 `--disable-features=LocalNetworkAccessChecks` 后 viewer 正常、导出成功。根治仍需代理/DNS。`gstatic` 404 仍在，但页面可渲染。
- ledger **38 ready / 30 failed / 0 generating**。未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。
- **建议：在 `lh3.google.com/rd-notebooklm` 下载链路修好前，不要用剩余 7 次 claim 跑新候选**——每条都会停在同一阶段。
- 证据：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-14T1140+0800-isolate-fix/report.json`；摘要 `sessions/2026-0914-notebooklm-download-blocked.md`；原始对话 `dialogues/2026-0914-notebooklm-automation.md`「1140 收集端跑批」。

### 1500 追加：修掉 `--no-sandbox`，演示文稿下载仍未解决

- 按「把问题修复后跑完」继续排查。**找到并修掉一个真缺陷**：`launch.cjs` 一直硬传 `--no-sandbox`，在 macOS 上会让 Chrome 下载路径崩溃——同一脚本同一浏览器，从本机 `127.0.0.1:8799` 下 3,000,000 B，带该参数时浏览器死亡且文件不落盘，去掉后**完整下完**。现改为按需 `LAG_NO_SANDBOX=1`。
- **演示文稿下载仍未修复**：PPTX/PDF 都在 8–59 KB 处中断（PPTX 实测 23,480 / 8,259 / 45,375 / 59,004 / 15,452 / 11,772 / 41,250 B；PDF 43,999 B）。停住后 `lsof` 无进程持有、100 秒字节数不变。
- 已用对照实验排除 7 个假设：headless 特有（有头同样失败）、选择器写错（`OPEN/MENU` 正常）、`setDownloadBehavior` bug（两种 API 一致）、本机下载整体损坏（本机 3 MB 能下完）、代理/fake-IP（`--no-proxy-server` 仍停 11,772 B）、HTTP/2 与 QUIC（`--disable-http2 --disable-quic` 仍停 41,250 B）、需拦 OOPIF（浏览器级 Fetch 证明该请求不经页面网络栈，是浏览器进程发起的下载导航）。
- 判断：属本机 TUN 网络（部分 utun 的 mtu 仅 1000–1380）对该大响应的中途切断，仓库代码修不了。建议调 TUN 的 MTU/TCP 或换出口后重试；链路一通，本条只需补导出与交付。
- 最终：ledger **38 ready / 30 failed / 0 generating**；本轮 claim 用 2，**当日剩余 7 未动**；未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站；两个失败原型工具已删除。提交 `e99d85f` 已推送。

## 0734 每日资源生产：来源隔离脚本阻断

决策：無涘（既有自动化范围授权） ｜ 记录：Codex

- 2026-09-14T07:34:07.665459+08:00：preflight ready_to_claim，候选10、当日初始claimed0；浏览器以已有持久配置启动，长期Notebook来源面板和Studio可用，演示文稿即时生成入口可用。ledger开始38 ready / 29 failed / 0 generating。
- 本轮 attempted1 / ready0 / remote_delivered0 / failed1 / skipped9 / remaining_today9；运行级失败1。唯一claim youtube-K_H6Bl4_qH0 / run-20260914073243-31674，来源导入成功，隔离失败后producer fail已落账。当前ledger38 ready / 30 failed / 0 generating。
- 根因实证：nblm-isolate-source.cjs的取消勾选循环固定pass<6；8个已选来源需取消7个，执行6次后仍选中目标与Hitman，共2个。未达到单来源要求，未发起总结/资产生成。为避免相同适配器缺陷继续消耗claim，停止批次；不是配额耗尽，不是无候选。
- 未重试失败条目、上传、ready发布、远端交付、补交历史文件、写PKM或触发Daily Check-in。后续先修复隔离循环并验证超过7来源的场景；本条failed仍需显式重跑授权。本轮未修改生产代码。
- 原始预检响应内容与报告：/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-14T073000+0800-automation/preflight.json、report.json；候选失败原始输出：item-1/report.json。首个preflight响应在工具输出中取得，preflight.json按该响应字段落盘，未再次预检。

原始对话：dialogues/2026-0914-notebooklm-automation.md「0730 每日资源自动化」。


## 2005 自动化：3 条「假失败」耗尽当日 claim（环境已恢复）

决策：無涘（既有连续跑批授权） ｜ 记录：DSH agent

- 2026-09-13T19:55–20:14+08:00：预检 ready_to_claim（2454 候选、在列 3、当日已 claim 7、剩余 3）。本轮 **attempted 3 / ready 0 / remote_delivered 0 / failed 3 / skipped 0**，**停止原因＝当日 10 次 claim 用尽**（`remaining_today: 0`）。
- 环境较清晨恢复：06:54–07:40 的 gstatic fake-ip／404 故障不再复现，浏览器就绪 **available**（notebook `2ce16a4b` 正文 26,107 字、来源 checkbox 6、Studio 三件控件齐全、无登录墙），演示文稿闸门 **available**；两项都在 claim 前完成。
- **三条失败是假失败**：来源卡片在元数据解析前先显示原始 URL，runner 拿 URL 与目录标题模糊匹配＝0 重叠，把**已成功导入**的来源判成错来源。复核来源面板：三条来源都在生产 notebook 中。**不是**网络、节流、配额或来源问题。
- **已修**并加回归测试：`automation/run-notebooklm-item.py` 新增 `source_identity_ok()`（URL 卡片只认精确 video id）＋ claim 前只读来源查找；`tests/lib/notebooklm-source-identity.test.ts` 走 `--identity-check` 调真身，6 用例（含反向对照）通过。全量 **225 单测通过**（原 219）、`astro check` 0 错。
- ledger **38 ready / 29 failed / 0 generating**（账目闭合，无孤儿 claim）。三条失败的来源已在生产 notebook，重跑只需生成＋导出，不再碰导入。未产出 ready／上传／交付；未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。
- **下一步需你明确授权**：重跑这三条 failed（skill 规定 failed 重跑须显式授权），且须等北京时间自然日翻转 claim 上限。上一场遗留的 `youtube-gPV0qmyGs-o` 补演示文稿收尾同样未做。
- 证据：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-13T1955+0800-import-identity-fix/report.json`；摘要 `sessions/2026-0913-notebooklm-batch.md`「1955 自动化」；原始对话 `dialogues/2026-0913-notebooklm-automation.md`「1955 收集端跑批」。

## 0740 自动化：NotebookLM 页面不可用

决策：無涘（既有自动化授权） ｜ 记录：Codex

- 2026-09-13T07:40:24+08:00：preflight ready_to_claim，今日已claim7、剩余3；本轮 attempted0 / ready0 / remote_delivered0 / candidate failed0 / run failed1 / skipped3。
- 当前ledger38 ready / 26 failed / 0 generating。最新失败记录称04:46节流闸门已开，05:06重试后浏览器崩溃；这是既有记录，不计入本轮尝试。
- 当前最小浏览器检查：probe退出1，slides create button not reachable；NotebookLM首页readyState complete但正文长度0、来源checkbox0、Studio不可见。browser-notebook-access unavailable，在claim前停止；不将通道失败写成无候选。当前未确认配额耗尽。
- 未claim/retry、生成、上传、交付、改ledger、写PKM或触发Daily Check-in。修复浏览器后才可继续；旧失败不自动重试。
- 原始预检与报告：/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-13T073456+0800-automation/preflight.json、report.json。
- 原始对话：dialogues/2026-0913-notebooklm-automation.md「0734 每日资源自动化」。


### NotebookLM 生产：2026-09-13 01:15 +0800（最新）

更新于 2026-09-13 01:15:00 +0800 · 记录者 DSH agent

- 用户授权连续跑批（「跑吧，后续也无需确认」）。本轮 attempted 4 / ready 2 / 远端交付 2 / failed 2 / skipped 4；当日 claim 用 6（含第 2 条的 2 次 bug 重试），**remaining 4 未消耗**。
- 交付：`youtube-hc8_W2PERZE`（HITMAN 关卡设计）→ `2026-0913-0044-level-spatial-design.json`（远端 blob `b9b5d75d…`）；`youtube-U-dtYFPoDlU`（叙事导师计划）→ `2026-0913-0102-narrative-expression.json`（远端 blob `b533aa35…`）。均经 fetch 后 blob 比对。ledger **38 ready / 26 failed / 0 generating**。
- **停止原因＝演示文稿容量节流**：演示文稿对话框出现「此内容将在几小时后生成。或者，升级可缩短等待时间。」且「立即生成」按钮消失（两次独立打开均复现）。演示文稿是必填三件之一，剩余候选都无法完成，故批次整体停止，未再消耗 claim。
- 流水线已工程化：新增单条端到端 `run-notebooklm-item.py`、串行跑批 `run-notebooklm-batch.sh`、只补导出发布的 `finish-notebooklm-item.py`、`notebooklm-split-answer.py`，以及 `automation/browser/` 下 11 个步骤工具。修掉 7 个会伪装成其他症状的致错点，最严重的是 **Studio 生成对话框有独立来源选择器且默认全选**，会静默产出「基于 N 个来源」的串源产物（已删卡重生成，并加提交前「必须 1 个来源」断言）。
- `youtube-gPV0qmyGs-o`（叙事驱动留存）信息图与思维导图已生成并留在 notebook，节流解除后只需补演示文稿再用 finish 脚本收尾；`youtube-ykPZcG8_mPU` 在停止时刚导入来源、无产物，已按阶段记 failed。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。
- **节流范围已确认＝账号级**：长期本 `880ad454` 同样被节流，换 notebook 无用；01:16–01:26 连续 6 次采样均未恢复（文案「几小时后」）。已新增 **claim 前闸门** `nblm-deck-available.cjs`：不可用则不领取（实测 claimed_today 前后均为 6，未浪费 claim）。
- 证据：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-13T0115+0800-batch-report.json`；摘要 `sessions/2026-0913-notebooklm-batch.md`。

### NotebookLM 生产：2026-09-12 23:59 +0800

更新于 2026-09-12 23:59:00 +0800 · 记录者 DSH agent

- 用户授权先试一条。本条为既有 `generating` 孤儿 `youtube-QBAM27YbKZg`（Fallout 4）的修复性重跑，不在本批 10 条预检清单内；其余 9 条未动。
- **交付阻塞已解除**：AI-Life-Mentor `main` 与 `origin/main` 为纯分叉（远端 briefings/pkm-index、本地 CV/ProjectInfo/scripts，零文件重叠），安全合并后推送；原 non-fast-forward 拒绝消失。
- **导出瓶颈根因已定位并修复**：三次历史失败同因——headless 下 viewer 下载 stall、页内 fetch 被 CSP/CORS 拦、canvas 跨域不可读、adapter 无 pageAssets 能力。新增 `automation/browser/asset-capture.cjs`（CDP Fetch 响应阶段＋流式 `takeResponseBodyAsStream`＋`IO.read`）直接取回 **lh3 原始字节**；思维导图沿用 SVG 抽取渲染；演示文稿浏览器重启后下载完成。实测坑（302 同 requestId、缓冲式 getResponseBody 死锁、缓存吞请求、clip scale>2 超时、fromSurface:false 忽略 clip）写入 `automation/browser/README.md`。
- 产物均上传图床并回读 sha256 一致：信息图 5,662,026B/2752×1536；思维导图 995,618B/2664×4621（全部展开核验：折叠 0、内容节点 51、层级列 4、渲染稳定）；演示文稿 19,741,391B/13 页 PPTX（整页图片式，中文简体）。
- 结果：attempted 1 / ready 1 / remote_delivered 1 / failed 0 / skipped 9；ledger **36 ready / 24 failed / 0 generating**；当日 remaining 9。inbox `2026-0912-2357-level-spatial-design.json` 提交 `ac64039` 并推送，远端 blob `ed7eaf90…` 与本地一致。注意：AI-Life-Mentor 为**私有**仓库，未认证 raw 读取对本仓库任何文件（含 README.md）均 404，交付判据须用 fetch 后的远端 ref＋blob 比对。
- 运行级事件：headless Chrome 在 pptx 下载 stall 后崩溃，`launch.cjs` 重启复用登录态、notebook 状态无损。**次序偏差（如实记录，未改写时间）**：本轮生成动作（思维导图约 23:36、演示文稿约 23:38 发起）早于 retry claim（23:44:14），因先做不耗配额的根因定位；当日 claim 计数为 1。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站。下一批不从本条自动扩大额度；预检清单其余 9 条须另行确认。
- 证据：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-12T2344+0800-fallout-export-fix/report.json`；摘要 `sessions/2026-0912-notebooklm-fallout-export-fix.md`。

### 历史快照

更新于 2026-09-10 19:05:00 +0800 · 记录者 muse-spark

## 当前状态

- 9-04 stale（`youtube-1hdXDgCh8rw`）经 retry（run-20260904044845-6015 → run-20260910181916-43520）已 **ready＋远端交付**：inbox `2026-0910-1857-design-fundamentals.json`，远端 `a59f087` 发布＋`3ece40a` 推送，blob 回读一致。四件：总结1796＋边界586；信息图 2752×1536；思维导图本 run Expand-all（74文本/0折叠/目视4级）＋新鲜导出 3278×5937；12页 deck。PicGo 4/4 未改设置。全库 ready34 / failed25 / generating0。
- viewer 定论已反转：等效路径存在（viewer 内 `Expand all nodes`，DOM＋目视双验），工具沉淀 `automation/browser/oopif-probe.cjs`；两例旧"无入口"结论已更正（ledger 历史不改写）。
- 现场教训：checkbox 索引漂移（label 原子＋重查）；dlto headless 无效（~/Downloads 即时搬运）；deck 按钮曾跳新本；误建空白本 08729983 未动。
- 今日 claimed2 / remaining8；图片铁律全程遵守；web_search 后端 402（未用外部结论）。
- 用户授权：失败的继续、没做完的继续；按规则实产（不放宽合同）；批次边界并发 1。

## 下一步

- 已派 `youtube-s_I07Iq_2XM` retry（prev 用最新 run-20260910135253-56675），同 recipe＋教训；回执后验 ledger＋blob。
- 其后：其余导出失败类 → 配额类 → 其他，`1wyToyTk3D0` 放最后；不写 PKM/Issue，不触发 Daily Check-in。
- 证据：runs/2026-09-10T182500+0800-merge-retry/report.json；ProjectInfo/sessions/2026-0909-notebooklm-preflight-2037.md。

## NotebookLM 自动化本轮：2026-09-11 07:46 +0800

更新于 2026-09-11 07:46:11 +0800 · 记录者 Codex

- 当前 ledger 35 ready / 25 failed / 0 generating；昨日旧阻塞已关闭，本轮不沿用其阻塞结论。
- preflight ready_to_claim，浏览器 available；尝试 1，ready 0，远端交付 0，failed 1，跳过 9，当日剩余 9。
- `youtube-t7VkrExQwSo` / `run-20260911073336-85741` 在长期 Notebook 单来源生产；导图已全部展开（4级、0折叠），但实际节点为英文，违反简体中文合同，已调用 fail。停止本轮，无重试，无确认的配额阻断。
- 总结回复未验收；信息图和 deck 最后观察到仍在生成，未导出/上传/ready/交付。不写 PKM、不触发 Daily Check-in。
- 下一轮继续预检新候选；生成导图前应明确填写简体中文主题要求，并验正文语言，不只看中文标题。失败资源不可自动重跑。
- 证据：本机 producer runs/2026-09-11T073225+0800/report.json；本轮记录见 sessions/2026-0911-notebooklm-language-failed.md。

## NotebookLM 自动化：2026-09-12 07:33 +0800

更新于 2026-09-12 07:34:17 +0800 · 记录者 Codex

- preflight ready_to_claim，候选10；本轮 attempted0 / ready0 / remote_delivered0 / candidate failed0 / run failed1 / skipped10 / remaining_today10。未确认资产配额耗尽。
- 当前 ledger 35 ready / 24 failed / 1 generating。既有 `youtube-QBAM27YbKZg` / `run-20260911205631-38417`（9-11 20:56领取）仍 generating；本轮未找到关闭或所有权交接证据，不能断言其仍在执行，也不覆盖此记录。
- 浏览器 CDP 可达；当前为空白 Notebook 与添加来源对话框，既有生产 Notebook 的来源/Studio 就绪状态 unknown。本轮 browser-notebook-access 运行级阻塞，同时保留串行生产约束。
- 未 claim/retry、生成、上传、交付、修改 ledger、写 PKM 或触发 Daily Check-in。下一步先关闭或明确交接既有生产，再运行新批次；不自动重试旧失败。
- 本机证据：/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/2026-09-12T073339+0800/report.json；同目录 preflight.json 保留本次预检响应内容。
