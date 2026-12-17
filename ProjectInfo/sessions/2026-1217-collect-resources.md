# 2026-12-17 收集端：图文 13+7，视频阶段无候选

决策：無涘（既有长期授权） ｜ 记录：DSH（scheduled collect-resources-about-game）

| 项目 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单启用），候选 2454，当日已 claim 0，剩余 20 |
| 图文 | claim 20/20；**ready 13、failed 7**；远端交付 13/13；合同复核 13/13 无问题 |
| 视频 | `no_candidate`（0 ready / 0 failed），未领取、未生成 |
| 清理 | 91 份已验证副本 / 768,180,224 字节，回执 `retention-20261217T145150657142.json`，0 issues |

未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。LAG 主分支本轮只提交本报告与进度更新（文档推送会自动触发站点部署）。

## 预检与就绪

- 07:40 预检 `scripts/notebooklm_producer.py preflight --limit 20` 存 `preflight.json`（唯一候选清单）：候选 2454，当日 claim 0，`order=library`，20 条候选按公共库清单顺序领取。
- 07:41–07:44 就绪检查（不耗 claim）：headed Chrome + 隔离画像 `~/.local/state/learn-about-games/browser-profile`，CDP 9223，`LAG_BROWSER_TTL_SECONDS=43200`，`LAG_CHROME_ARGS=--disable-features=LocalNetworkAccessChecks`。Studio 面板 true / 10 个新建按钮 / 1051 卡；deck「立即生成」可用；Chat composer 可用；登录无提示 → `available`。证据 `browser-readiness.json`、`probe-*.json`、`page-state.out`。

## 运行分段

| 分段 | 时间 | 结果 |
| --- | --- | --- |
| 1 | 07:44:18–10:31:47 | 8 条 claim：ready 4 / failed 4。09:47:05 驱动在 6 条后重开浏览器，09:48:19 恢复。第 8 条后候选 `hXgG3IQLI_w` 在 10:31:47 被 `studio_unavailable` 挡在 claim 前（panel=false / createButtons=0，reload 已尝试），驱动停批，未耗 claim |
| 2 | 10:47:55–13:44:17 | 监督脚本 10:32:05 重开浏览器（10:47:55 就绪）后 9 条 claim：ready 6 / failed 3。`hXgG3IQLI_w` 10:48 补领成功。驱动在 12:51:38 重开浏览器（12:52:53 恢复）。第 9 条 `Zp4tJQJKIPs` 导出失败后，候选 `E2pYKwdo2Ww` 在 13:44:17 被 claim 前 studio-read CDP 超时挡下，未耗 claim |
| 3 | 13:46:00–14:47:01 | 监督脚本 13:44:35 重开浏览器（13:46:00 就绪）后 3 条 claim：ready 3 / failed 0（`E2pYKwdo2Ww`、`73Pqsk74Jc0`、`eBCYOSbQtBg`）。随后预检 `daily_limit_reached`，停止 |

- 运行级监督脚本仅做两件事：预检仍有候选且 Studio 面板不渲染时重开浏览器；每段后重新调用文档化驱动 `automation/run-notebooklm-batch.sh 20`。并发 1、自动重试 0，不重领失败候选、不改管线。
- 两次 claim 前阻断均未消耗 claim；重开浏览器后同一条候选补领成功。
- 10:06:37 `ARBNHvxiwiU` 的远端交付步骤失败：`publish-notebooklm-resource.sh` 的 `git push origin main` 报 `LibreSSL SSL_ERROR_SYSCALL`（`ITEM_FAIL stage=deliver`，rc=128），ledger 保持 `ready`，ready JSON `2026-1217-1006-game-feel-feedback.json` 已在本地提交（`411690a6`、`2c3ea5a9`）。11:06:21 `hXgG3IQLI_w` 成功推送（`db6614a9`）时把它一并带上；`origin/main` 已可回读该文件，13/13 远端 sha256 复核通过。未重新调用 NotebookLM。

## 失败归类（7 条，均按技能记 failed，未自动重试）

- `generation` ×1：`LxWq65CZBU8`（Marvel's Spider-Man AI Postmortem）— 演示文稿卡 2700 s 未就绪（无该类型卡出现，9 次强制刷新 Studio 列表，cards=1057）；信息图与思维导图已先就绪。
- `export` ×4：
  - `XTu1_EDwWYs`（The UX Challenges of Adapting Classic UNO to Mobile）— 思维导图已打开并点展开，但 `VERIFY counts [12,12] columns 2 contentNodes 6 expandAffordances 5` → `MINDMAP_FAIL: 5 node(s) still collapsed`。
  - `h6rFEiW-v8Y`（Closing Down Game Communities: How to Plan a Dignified Breakup）— 演示文稿捕获失败后回退查看器下载，`DECK_FAIL: no completed pptx within 300s null`。
  - `JBp8zvLVsgg`（Procedural World Generation of Far Cry 5）— 演示文稿捕获回退查看器下载，`DECK_FAIL: no completed pptx within 300s null`。
  - `Zp4tJQJKIPs`（What I Learned About Tools Development From Games Industry Legends）— 思维导图 `MINDMAP_FAIL: no mind-map viewer frame appeared; frames seen: []`。
- `isolate-source` ×1：`P7SDByLlCHw`（Don't Call Them Whales: F2P Spenders and Virtual Value）— `keep target matched 0 sources, expected exactly 1; total 311; near matches: []`。
- `upload` ×1：`oRHl2PLKwfY`（Technical Tools for Authoring Branching Dialogue）— 信息图上传成功后，下一步上传报 `<urlopen error EOF occurred in violation of protocol (_ssl.c:1129)>`。

## 交付与合同

- 13 份 ready 全部写入 AI-Life-Mentor `notebooklm-resources/`，逐份 `git show origin/main:<path>` 回读字节并比 sha256，13/13 一致。
- 合同复核 13/13：`contract_version=2`、`producer_status=ready`、`content_summary`/`boundary`/`source.url` 非空、三项资产 https 链接齐全、思维导图 `expansion_verification.method=notebooklm-viewer`、`observed_depth` 3–4、`collapsed_node_count=0`。
- 13 份 ready 文件：`2026-1217-0802-production-iteration.json`、`2026-1217-0920-practitioner-interviews-podcasts.json`、`2026-1217-0946-prototyping-experimentation.json`、`2026-1217-1006-game-feel-feedback.json`、`2026-1217-1106-leadership-creative-direction.json`、`2026-1217-1210-criticism-values-history.json`、`2026-1217-1230-career-industry-practice.json`、`2026-1217-1251-research-player-experience.json`、`2026-1217-1312-playtesting.json`、`2026-1217-1330-chinese-industry-cross-discipline.json`、`2026-1217-1405-systems-mechanics.json`、`2026-1217-1426-design-fundamentals.json`、`2026-1217-1446-practitioner-interviews-podcasts.json`。

## 视频阶段

- `media_policy.video.enabled = true`。重开 headed Chrome 后检查：Studio 面板 true / 10 个新建按钮 / 1108 卡，其中 187 张视频卡（`video-studio-probe.json`）。
- 注册器 `learning-video.mjs next` 返回 `{"ok":true,"status":"no_candidate","candidate":null}`；按技能执行 `node automation/run-learning-video-batch.mjs --max 20`，输出 `[no-candidate] {"status":"no_candidate"}` / `[done] {"ready":0,"failed":0,"stop_reason":"no_candidate",...}`。
- 原因（已核实）：Mentor 计划 `learning/plan.json` 只有 1 条材料（Venba 叙事，`2026-1108-0811-narrative-expression.json`），且已有视频记录；技能规定没有候选即结束视频阶段，不改按最近入库顺序补选。没有领取、未生成、未消耗视频额度。

## 清理

- `prune-delivered-notebooklm.py --batch-dir ... --apply`：删除 91 份已验证可从远端取回的媒体副本 / 768,180,224 字节；0 issues。回执 `~/.local/state/learn-about-games/notebooklm-daily/retention-20261217T145150657142.json`（mentor_commit `de8e59e0…`，artifact_commit `bf2138ac…`）。报告、账本、浏览器资料、未交付文件和条目摘要继续保留。

## 未修的缺陷与下一步

- 7 条失败（`LxWq65CZBU8`、`XTu1_EDwWYs`、`P7SDByLlCHw`、`h6rFEiW-v8Y`、`JBp8zvLVsgg`、`oRHl2PLKwfY`、`Zp4tJQJKIPs`）的重跑需本人显式授权；工作本 1108 卡是否轮换仍待本人决定。本轮未改共享管线。
- 本轮失败集中在导出（4 条：2 条演示文稿下载 300 s 内无完整文件、1 条思维导图展开后仍折叠、1 条查看器帧未出现），其余为生成超时、来源隔离、上传 EOF 各 1 条。

## 证据

- 批次报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261217T0740-scheduled/batch-report.json`
- 预检原始响应：同目录 `preflight.json`
- 就绪证据：同目录 `browser-readiness.json`、`probe-studio.json`、`probe-deck.json`、`probe-chat.json`、`page-state.out`
- 驱动与监督日志：同目录 `batch-supervisor.log`、`launch.log`、`launch-supervisor.log`、`launch-video.log`、`video.log`、`video-studio-probe.json`
- 清理输出与回执：同目录 `prune.out`；`~/.local/state/learn-about-games/notebooklm-daily/retention-20261217T145150657142.json`
- 逐条条目目录：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-12-17T*`（媒体副本已清理，保留 report/result/summary/boundary）
