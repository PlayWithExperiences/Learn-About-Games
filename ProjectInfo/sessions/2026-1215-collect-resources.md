# 2026-12-15 收集端跑批（20 次 claim：图文 12+8；视频阶段无候选）

决策：無涘（既有自动化长期授权）｜执行与记录：DSH agent（定时任务 07:40）

## 结果

| 阶段 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单启用），候选 2454，当日已 claim 0，剩余 20 |
| 图文 | claim 20/20；**ready 12、failed 8**；远端交付 12/12；合同复核 12/12 无问题 |
| 视频 | `no_candidate`（0 ready / 0 failed），未领取、未生成 |
| 清理 | 84 份已验证副本 / 673,042,432 字节，回执 `retention-20261215T154745186607.json` |

未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。LAG 主分支本轮只提交本报告与进度更新。

## 预检与就绪

- 首轮预检 `scripts/notebooklm_producer.py preflight --limit 20` 存 `preflight.json`（唯一候选清单）。当日 claim 计数 0，`order=library`（公共库选题清单启用），20 条候选按清单顺序领取。
- 就绪检查（不耗 claim）：headed Chrome + 隔离画像 `~/.local/state/learn-about-games/browser-profile`，CDP 9223，`LAG_BROWSER_TTL_SECONDS=43200`，`--disable-features=LocalNetworkAccessChecks`。07:41 启动后即见 Studio 面板 true / 9 个新建按钮 / 937 卡，deck「立即生成」可用，Chat composer 可用，登录无提示 → `available`。证据 `browser-readiness.json`、`probe-*.json`。

## 运行分段与中断

| 分段 | 时间 | 结果 |
| --- | --- | --- |
| 1 | 07:42–11:51 | 11 条 claim（ready 4 / failed 7）；第 12 条 `jYpWNHk4wm4` 在 11:51:38 被 `studio_unavailable` 挡在 claim 前（面板 false / 0 新建按钮，reload 无效），驱动停批，未耗 claim |
| 网络中断 | 11:50–12:41 | 见下方「网络与代理」 |
| 2 | 12:41–13:00 | 隧道恢复后 claim `jYpWNHk4wm4`（失败于导出）；下一条 `N8tHDzxfLQQ` 在 13:00:39 又被 `studio_unavailable` 挡在 claim 前，未耗 claim |
| 3 | 13:02–15:42 | 重开浏览器后 8 条 claim（ready 7 / failed 1），随后预检 `daily_limit_reached`，收尾 |

- 运行级监督脚本只做两件事：预检仍有候选且 Studio 面板不渲染时重开浏览器；每段后重新调用文档化驱动 `automation/run-notebooklm-batch.sh 20`。并发 1、自动重试 0，不重领失败候选、不改管线。
- 两次 claim 前阻断（11:51、13:00）重开浏览器后都补做成功（12:41、13:02 领取），没有消耗 claim。
- 14:13 在 `7EwjnUPsnYA` 期间曾读到卡片数短暂降到 3，下一次刷新恢复 979 张，等卡继续正常。

## 失败归类（8 条，均按技能记 failed，未自动重试）

- `export` ×3：`Dzx1r1z6NqY`（导图 `MINDMAP_FAIL: no mind-map viewer frame appeared; frames seen: []`）、`GlvGeiw3TDQ`（演示文稿捕获回退后 `DECK_FAIL: card not found`）、`jYpWNHk4wm4`（演示文稿捕获与查看器下载两路都 `card not found`）。三条产物卡都已生成并读出。
- `generation` ×2：`amlwcI8dh_g`（演示文稿）、`HnguuY9IRro`（信息图）。实际在超时前已在 Studio 看到新的错误卡「未能生成演示文稿／信息图生成失败」，但同类错误行的解析键已出现在生成前基线（`duplicate_title_keys`），`classify_cards` 的「基线没有才算是新失败」判断没有把它识别为失败，于是空等到 2700 s 超时。属已知缺陷，本轮未改管线。
- `isolate-source` ×1：`K65xC25INEg`（`keep target matched 0 sources, expected exactly 1; total 272`）。
- `summary` ×1：`dDgyBKkSf7A`（`ANSWERS: 9 | newest length: 7360 | required: 10`）。
- `upload` ×1：`tuuw9qPFAF0`（信息图、导图上传成功且远端 sha256 一致；演示文稿上传时 `<urlopen error EOF occurred in violation of protocol (_ssl.c:1129)>`）。

## 交付与合同

- 12 份 ready 全部写入 AI-Life-Mentor `notebooklm-resources/`，逐份 `git show origin/main:<path>` 回读字节并比 sha256，12/12 一致。
- 合同复核 12/12：`contract_version=2`、`producer_status=ready`、`content_summary`/`boundary`/`source.url` 非空、三项资产 https 链接齐全、思维导图 `expansion_verification.method=notebooklm-viewer`、`observed_depth` 3–4、`collapsed_node_count=0`。
- 12 份 ready 文件：`2026-1215-0759-prototyping-experimentation.json`、`2026-1215-0817-practitioner-interviews-podcasts.json`、`2026-1215-1053-leadership-creative-direction.json`、`2026-1215-1134-playtesting.json`、`2026-1215-1320-research-player-experience.json`、`2026-1215-1338-criticism-values-history.json`、`2026-1215-1400-career-industry-practice.json`、`2026-1215-1423-chinese-industry-cross-discipline.json`、`2026-1215-1443-prototyping-experimentation.json`、`2026-1215-1504-practitioner-interviews-podcasts.json`、`2026-1215-1522-design-fundamentals.json`、`2026-1215-1541-production-iteration.json`。

## 网络与代理

- ~11:50–12:41 代理隧道中断（运行级）：Clash Verge 内核仍活、127.0.0.1:7897 在监听，但节点延迟测试全部 504 Timeout；经代理访问 `github.com` 与 `notebook.google.com` 都是 `000`，直连 github 也 `SSL_ERROR_SYSCALL`，国内直连站点正常。
- 监督脚本在 11:51:56 重开 Chrome 后页面落在 `chrome-error://chromewebdata/`，等待到 12:26:14 因 `browser_unavailable` 有界停止。12:41:37 隧道恢复（两端点 200），重新启动监督脚本后 12:41:51 自动续跑，中断期间未丢 claim。
- 没有重启服务、没有新建代理或改端点；AI-Life-Mentor 仓库本地 `http(s).proxy`（昨天设的）保留原样，未改全局。

## 视频阶段

- `media_policy.video.enabled = true`，按技能执行 `node automation/run-learning-video-batch.mjs --max 20`，输出 `{"status":"no_candidate"}`。
- 原因（已核实）：Mentor 计划 `learning/plan.json` 只有 1 条材料（Venba 叙事，`2026-1108-0811-narrative-expression.json`），且已有视频记录；技能规定没有候选即结束视频阶段，不改按最近入库顺序补选。今天 12 份新资源没有自动变成视频。

## 未修的缺陷与下一步

- `classify_cards` 对同名旧错误行的盲区：本轮两条 generation 因此白等到 2700 s（实际错误卡早已出现）。建议后续让「新出现的有错误文案的卡」按卡片身份而不是解析键判定；本轮不改共享管线。
- 失败 8 条的重跑（需本人显式授权）、工作本 985+ 卡是否轮换，留待本人决定。
- 代理隧道在中午断了约 50 分钟，建议自行排查出口连通性。

## 证据

- 批次报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261215T0740-scheduled/batch-report.json`
- 预检原始响应：同目录 `preflight.json`
- 就绪证据：同目录 `browser-readiness.json`、`probe-studio.json`、`probe-deck.json`、`probe-chat.json`、`page-state.out`
- 驱动日志：同目录 `batch-supervisor.log`、`supervisor.out`、`launch*.log`、`video.log`
- 清理回执：`~/.local/state/learn-about-games/notebooklm-daily/retention-20261215T154745186607.json`
- 逐条条目目录：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-12-15T*`
