# 2026-12-16 收集端跑批（20 次 claim：图文 17+3；视频阶段无候选）

决策：無涘（既有自动化长期授权）｜执行与记录：DSH agent（定时任务 07:40）

## 结果

| 阶段 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单启用），候选 2454，当日已 claim 0，剩余 20 |
| 图文 | claim 20/20；**ready 17、failed 3**；远端交付 17/17；合同复核 17/17 无问题 |
| 视频 | `no_candidate`（0 ready / 0 failed），未领取、未生成 |
| 清理 | 119 份已验证副本 / 999,018,496 字节，回执 `retention-20261216T143230837152.json`，0 issues |

未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。LAG 主分支本轮只提交本报告与进度更新（文档推送会自动触发站点部署）。

## 预检与就绪

- 07:40 预检 `scripts/notebooklm_producer.py preflight --limit 20` 存 `preflight.json`（唯一候选清单）：候选 2454，当日 claim 0，`order=library`，20 条候选。
- 07:41–07:42 就绪检查（不耗 claim）：headed Chrome + 隔离画像 `~/.local/state/learn-about-games/browser-profile`，CDP 9223，`LAG_BROWSER_TTL_SECONDS=43200`，`--disable-features=LocalNetworkAccessChecks`。Studio 面板 true / 10 个新建按钮 / 991 卡；deck「立即生成」可用；Chat composer 可用；登录无提示 → `available`。证据 `browser-readiness.json`、`probe-*.json`、`page-state.out`。

## 运行分段

| 分段 | 时间 | 结果 |
| --- | --- | --- |
| 1 | 07:43:35–10:11:34 | 8 条 claim：ready 7 / failed 1（`r8_8wotJOUM` 导出）。09:36:26 第 6 条后驱动按时重开浏览器（09:37:18 恢复）。第 9 条 `Poi67i2GDns` 在 10:10:19–10:11:34 被 `studio_unavailable` 挡在 claim 前（panel=false / createButtons=0，reload 无效），未耗 claim |
| 2 | 10:12:47–14:29:01 | 监督脚本 10:11:52 重开浏览器（10:12:47 就绪）后补领 `Poi67i2GDns`（10:12:51，generation 失败）。12 条 claim：ready 10 / failed 2；驱动在 12:38:02、14:27:52 各重开浏览器一次（12:39:00、14:28:56 恢复）。14:29:01 预检 `daily_limit_reached`，收尾 |

- 运行级监督脚本仅做两件事：预检仍有候选且 Studio 面板不渲染时重开浏览器；每段后重新调用文档化驱动 `automation/run-notebooklm-batch.sh 20`。并发 1、自动重试 0，不重领失败候选、不改管线。
- 10:11:34 的 claim 前阻断未消耗 claim；重开浏览器后同一条候选 10:12:51 补领成功。
- 11:39:25 `XodIFnxCcPQ` 的远端交付步骤瞬时失败：ready JSON 已写入并本地提交（`2b887e56`），`publish-notebooklm-resource.sh` 的 `git push origin main` 报 `LibreSSL SSL_ERROR_SYSCALL`，驱动记 `ITEM_FAIL stage=deliver`（rc=1），ledger 保持 `ready`。下一条 `91gkYNLKsCI` 11:59:07 成功推送时把该提交一并推送；`origin/main` 已有 `notebooklm-resources/2026-1216-1139-narrative-expression.json`，17/17 远端 sha256 复核通过。未重新调用 NotebookLM，未重跑生成。
- 另：驱动在第 2 段第 12 条后（14:27:52）按「每 6 条」节奏重开浏览器，随后预检 `daily_limit_reached` 停止。

## 失败归类（3 条，均按技能记 failed，未自动重试）

- `generation` ×1：`Poi67i2GDns`（AMA: Brian Horton）— `stacked_bar_chart` 信息图卡 2700 s 未就绪（9 次强制刷新 Studio 列表，cards=1018）。Studio 已能看到新的错误卡「信息图生成失败」「未能生成演示文稿」，但同类错误行的解析键已在生成前基线（`duplicate_title_keys`），`classify_cards` 的「基线没有才算是新失败」判断没有把它识别为失败，于是空等到 2700 s 超时。属已知缺陷，本轮未改管线。
- `export` ×2：`r8_8wotJOUM`（Warframe 社区关系）— 演示文稿捕获回退到查看器下载后 `OPEN: card not found` / `DECK_FAIL: card not found`，卡片已生成并回读（《星际战甲》社区运营复盘）；`9rOtJCUDjtQ`（Frostpunk）— 思维导图查看器已执行展开，`VERIFY counts [12,12] columns 2 contentNodes 6 expandAffordances 5`，随后 `MINDMAP_FAIL: 5 node(s) still collapsed`；卡片已生成并回读（冰汽时代游戏编程架构思维导图），三件产物在导出前都已就绪。

## 交付与合同

- 17 份 ready 全部写入 AI-Life-Mentor `notebooklm-resources/`，逐份 `git show origin/main:<path>` 回读字节并比 sha256，17/17 一致。
- 合同复核 17/17：`contract_version=2`、`producer_status=ready`、`content_summary`/`boundary`/`source.url` 非空、三项资产 https 链接齐全、思维导图 `expansion_verification.method=notebooklm-viewer`、`observed_depth` 3–4、`collapsed_node_count=0`。
- 17 份 ready 文件：`2026-1216-0800-production-iteration.json`、`2026-1216-0819-design-fundamentals.json`、`2026-1216-0839-balance-economy.json`、`2026-1216-0859-systems-mechanics.json`、`2026-1216-0917-practitioner-interviews-podcasts.json`、`2026-1216-0936-prototyping-experimentation.json`、`2026-1216-0955-game-feel-feedback.json`、`2026-1216-1119-level-spatial-design.json`、`2026-1216-1139-narrative-expression.json`、`2026-1216-1159-criticism-values-history.json`、`2026-1216-1218-playtesting.json`、`2026-1216-1237-career-industry-practice.json`、`2026-1216-1256-research-player-experience.json`、`2026-1216-1315-chinese-industry-cross-discipline.json`、`2026-1216-1335-production-iteration.json`、`2026-1216-1355-design-fundamentals.json`、`2026-1216-1415-balance-economy.json`。

## 视频阶段

- `media_policy.video.enabled = true`。先核对浏览器：重开 headed Chrome 后 Studio 面板 true / 10 个新建按钮 / 1051 卡含 187 张视频卡（`video-studio-probe.json`）。
- 注册器 `learning-video.mjs next` 返回 `{"ok":true,"status":"no_candidate","candidate":null}`；按技能执行 `node automation/run-learning-video-batch.mjs --max 20`，输出 `[no-candidate] {"status":"no_candidate"}` / `[done] {"ready":0,"failed":0,"stop_reason":"no_candidate",...}`。
- 原因（已核实）：Mentor 计划 `learning/plan.json` 只有 1 条材料（Venba 叙事，`2026-1108-0811-narrative-expression.json`），且已有视频记录；技能规定没有候选即结束视频阶段，不改按最近入库顺序补选。今天 17 份新资源没有自动变成视频。未领取、未生成。

## 清理

- `prune-delivered-notebooklm.py --batch-dir ... --apply`：删除 119 份已验证可从远端取回的媒体副本 / 999,018,496 字节；0 issues。回执 `~/.local/state/learn-about-games/notebooklm-daily/retention-20261216T143230837152.json`（mentor_commit `98d7327a…`，artifact_commit `5eee189f…`）。报告、账本、浏览器资料、未交付文件和条目摘要继续保留。

## 未修的缺陷与下一步

- `classify_cards` 对同名旧错误行的盲区（`Poi67i2GDns` 白等 2700 s）；本轮不改共享管线。
- 3 条失败（`Poi67i2GDns`、`r8_8wotJOUM`、`9rOtJCUDjtQ`）的重跑需本人显式授权；工作本 1051 卡是否轮换仍待本人决定。
- 11:39 一次 git push `SSL_ERROR_SYSCALL`（下一条推送自愈）；未改代理或全局 git 配置。

## 证据

- 批次报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261216T0740-scheduled/batch-report.json`
- 预检原始响应：同目录 `preflight.json`
- 就绪证据：同目录 `browser-readiness.json`、`probe-studio.json`、`probe-deck.json`、`probe-chat.json`、`page-state.out`
- 驱动与监督日志：同目录 `batch-supervisor.log`、`launch*.log`、`video.log`、`video-studio-probe.json`
- 清理输出与回执：同目录 `prune.out`；`~/.local/state/learn-about-games/notebooklm-daily/retention-20261216T143230837152.json`
- 逐条条目目录：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-12-16T*`（媒体副本已清理，保留 report/result/summary/boundary）
