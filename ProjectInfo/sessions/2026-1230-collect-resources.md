# 2026-12-30 收集端：轮换新工作本后跑满 20 次 claim，11 ready / 9 failed

决策：無涘（既有长期授权）｜记录：DSH（scheduled collect-resources-about-game）

| 项目 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单 07:10 更新），候选 2454，当日 claim 0，剩余 20；保存原始 `preflight.json` 后按固定顺序处理 |
| 工作本 | 旧本 a136176d 已达来源上限（501 来源，添加来源按钮禁用）；按技能轮换为新建的 f2f44865「Learn About Games 工作本 2026-12」；旧本及既有来源原样保留 |
| 图文 | 20/20 claim 用尽；ledger **ready 11、failed 9、skipped 0、remaining 0**；串行、失败不自动重试 |
| 独立核对 | **11/11 通过**：远端 ready JSON 逐字节一致、v2 合同、YouTube oEmbed 来源归属、图片与 PPTX 完整性；思维导图深度 3（1 条 4）、折叠 0；11 份 PPTX 7–15 页且中文 OCR 均过；Google Drive MD5/大小均匹配 |
| 视频 | `no_candidate`（0 ready / 0 failed）：计划仅 Venba 且已有 ready 视频记录；探针通过，next/batch 均无候选 |
| 清理 | `prune-delivered-notebooklm.py --apply`：**77 份移除（55 artifact + 22 converted-source-png）/ 577,830,912 allocated bytes / `issues=[]`**；回执 `retention-20261230T124809049530.json` |
| 停批 | 20 次 claim 已用尽 |

## 现在可用的 11 份内容

以下均已通过独立来源、合同、产物与远端交付核对，当前状态为「已交付到 AI-Life-Mentor 持久化待学习队列」，**尚未写入 PKM，也不能直接在 PWE App 查看**。

1. Game Server Performance on Tom Clancy's The Division 2 — `2026-1230-0824-systems-mechanics.json`
2. Implementing Pixar's Brain Trust Model at King and How It All Went Wrong — `2026-1230-0909-collaboration-teams.json`
3. Roguelikes And Narrative Design With Hades Creative Director Greg Kasavin - GDC Podcast — `2026-1230-0925-narrative-expression.json`
4. Math for Game Programmers: Dark Secrets of the RNG — `2026-1230-0944-balance-economy.json`
5. GDC19 Flash Forward: You Can Take an Arrow to the Knee and Still Be an Adventurer — `2026-1230-1018-criticism-values-history.json`
6. Networking Etiquette for the Modern Games Industry Professional — `2026-1230-1033-career-industry-practice.json`
7. The Gamer's Brain, Part 3: The UX of Engagement and Immersion (or Retention) — `2026-1230-1053-research-player-experience.json`
8. Art Direction Bootcamp: Building a Visual Threshold — `2026-1230-1110-leadership-creative-direction.json`
9. Writing Tools Faster: Design Decisions to Accelerate Tool Development — `2026-1230-1141-production-iteration.json`
10. Reliving the Horror: Taking Resident Evil 7 Forward by Looking Back — `2026-1230-1204-design-fundamentals.json`
11. High Resolution Pixel Art and Animation — `2026-1230-1222-game-feel-feedback.json`

## 9 条失败（未自动重试）

| resource_id | 标题 | 阶段 | 可核查原因 |
| --- | --- | --- | --- |
| `youtube-Dy0zcMDhgnc` | GDC Plays Command & Conquer Remastered Collection with Jim Vessella | export | 思维导图查看器首点未打开：`MINDMAP_FAIL: no mind-map viewer frame appeared; frames seen: []` |
| `youtube-UjOvD6qOGFs` | GDC 2018 Flash Forward: Game Design Beyond Screens and Joysticks | export | 思维导图全部展开后仅 2 层（`depth 2 below root, need >= 3`），不满足三级合同 |
| `youtube-TmAU8aPekEo` | Physical Animation in Star Wars Jedi: Fallen Order | generation | 演示文稿卡片报「未能生成演示文稿。请试试其他内容。」 |
| `youtube-bbn64jIHjCo` | Complete Postmortem of Marketing Campaign for This War of Mine | isolate-source | 来源导入后超过 180 秒仍为 URL 占位、无可勾选复选框（`keep target matched 0 sources`） |
| `youtube-vUwwrqFD_dM` | A Playful Approach to Prototyping for Virtual Reality | isolate-source | 同上；两条占位源在本轮结束时仍以 URL 形式留在工作本 |
| `youtube-L27Qb20AYmc` | Environment Design as Spatial Cinematography: Theory and Practice | export | 演示文稿页面抓取失败后回退查看器下载报 `DECK_FAIL: card not found` |
| `youtube-cZgjRcYGkY8` | Why do God of War's Characters Keep Spoiling Puzzles? | export | 本轮修复补丁一度漏写表达式收尾，回退页求值 `page eval failed: Uncaught`；11:27 修复并推送，本条未 retry |
| `youtube-uLAt840vwbM` | Bringing Replays to World of Tanks: Mercenaries | summary | 等 420 秒后最新助手回答仅 8 字符、未达 800 字（`EXTRACT_FAIL: empty or shorter than 800 chars`） |
| `youtube-gJznYYn3g1A` | GDC Plays Age of Wonders: Planetfall with Lennart Sas | upload | 三项产物已生成导出，上传时 `urlopen error EOF occurred in violation of protocol (_ssl.c:1129)`，未产生 ready |

九条均由 producer 原子记 `failed` 并保留 `generation_run_id`；**未重试，需本人明确授权后方可逐条 retry**。

## 运行级事件与修复

- **工作本轮换**：旧本 a136176d 页面显示「此笔记本已达到来源数量上限。升级」，添加来源按钮 `disabled=true`，来源面板 501 个复选框（`page-evidence.out`、`diag-add-source.out`）。确认无可复用工作本且运行时可通过首页「新建笔记本」创建后，新建 f2f44865 并命名「Learn About Games 工作本 2026-12」；0 来源 0 卡片（`probe-studio-new.json`）。旧本原样保留。修改 `automation/run-notebooklm-item.py` 默认 `NOTEBOOK_URL` 到新本并注释轮换原因（提交 82c2a21）。
- **空本门禁**：新本 0 来源时点击「演示文稿」创建控件不发对话框而转为一条对话消息，旧探针会误报不可用并留下对话噪声。`nblm-deck-available.cjs` 增加空本推迟分支（0 来源且无复选框时返回 `available:true, deferred:true`）；误触发的对话记录已在开工前清理。来源导入后的正常门禁与条目内重探不变（82c2a21，回归 `tests/automation/notebooklm-deck-empty.test.mjs`）。
- **思维导图首点丢帧**：`nblm-export-mindmap.cjs` 在无查看器帧时把卡片再点一次并再等一段（5fdfeb5，回归 `notebooklm-mindmap-retry.test.mjs`）；item 2 起该项正常。
- **演示文稿回退**：`nblm-export-deck.cjs` 在回退查询 `card not found` 时重载 Studio 列表一次再试；期间补丁 3848444 漏写表达式收尾、277df60 修复（277df60 的 CI 因回归测试文件语法错误失败，6ce6d46 修测试后通过；277df60 的部署被跳过，6ce6d46 部署成功）；对应 `notebooklm-deck-fallback.test.mjs`。
- **浏览器例行重启**：处理满 6、12、18 条时由 supervisor 重开隔离 headed Chrome，三次均第 1 次面板检查恢复。
- **来源身份守卫**：本轮使用 runs 目录内 `run-item-guarded.py` 包装器；未触发中止（`guard-aborts.ndjson` 未生成）；11 条 ready 均新导入、无复用，导入/隔离标题与目录一致。
- **独立核对**：初次匿名 GitHub API 对图片 403 限流；改用已认证 `gh api` 经既有本机代理重查 22 张图，全部通过。来源归属核验将「摘要必须原样包含英文标题」降为信息项（`youtube-bcXxyKqgV0c` 的中文总结只写《全境封锁 2》）；oEmbed/导入/隔离三项仍为硬条件，11/11 通过。

## 视频阶段（可选私人学习）

- 基础批次结束后读取 `learning/plan.json`：`media_policy.video.enabled=true`；计划仅 1 条材料 Venba（`source:https://www.youtube.com/watch?v=2RPdqg5fiz8`），已有 ready 视频记录。
- 只读探针：已登录、`ULTRA`、页面可读，可见且可用的「视频概览」控件 1 个；`learning-video.mjs next` 返回 `no_candidate`；`node automation/run-learning-video-batch.mjs --max 20` 退出 0，日志 `[no-candidate]` 与 `[done] ... "stop_reason":"no_candidate"`。
- 待下载暂存目录 0 项；未领取、未生成、未耗视频额度，未发生配额阻断。证据：`video-studio-probe.out`、`video-next.json`、`video.log`、`video-stage.json`。

## 清理与边界

- 清理前已写完 `batch-report.json`；随后 `prune-delivered-notebooklm.py --batch-dir <本轮 runs 目录> --apply` rc=0，移除 77 份 / 577,830,912 allocated bytes，`issues=[]`，回执 `retention-20261230T124809049530.json`（`prune-result.json` 记录摘要）。失败项、未交付产物、报告、账本、审计 JSON 与浏览器资料保留。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布收集内容到公开网站；`ready` 仅为持久化队列运输态。未新增付费服务；未创建新排程。
- 收尾后关闭隔离 headed Chrome，无残留采集进程。

## 待本人决定

1. 本轮 9 条 failed 是否授权逐条 `retry`（保留旧失败、重新计入 claim）；其中 `youtube-cZgjRcYGkY8` 的导出失败是本轮补丁瑕疵所致，补丁已修复。
2. 来源导入后 URL 占位长期不解析（2 条）、演示文稿页面抓取偶发失败后回退、上传阶段 SSL EOF 是否授权继续排查共享管线。
3. 昨日 3 条及更早的 failed 重试授权仍未使用，与本轮 9 条分开。

## 证据

- 批次报告：`~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261230T0740-scheduled/batch-report.json`
- 同目录：`preflight.json`、`browser-readiness.json`、`supervisor.log`、`supervisor-state.json`、`final-outcome.json`、`items.ndjson`、`items/`、`run-item-guarded.py`
- 独立核对：`ready-verification.json`、`verify-ready.out`、`verify-retry-gh.out`、`ocr-evidence/`
- 视频：`video-studio-probe.out`、`video-next.json`、`video.log`、`video-stage.json`
- 清理：`prune.out`、`prune-result.json`、`retention-20261230T124809049530.json`
