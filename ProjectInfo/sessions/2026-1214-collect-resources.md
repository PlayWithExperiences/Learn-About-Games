# 2026-12-14 收集端跑批（20 次 claim：图文 11+9；视频阶段无候选）

决策：無涘（既有自动化长期授权）｜执行与记录：DSH agent（定时任务 07:40）

## 结果

| 阶段 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单已启用），候选 2454，当日已 claim 0，剩余 20 |
| 图文 | claim 20/20；**ready 11、failed 9**；远端交付 11/11；合同复核 11/11 无问题 |
| 视频 | `no_candidate`（0 ready / 0 failed），未领取、未生成 |
| 清理 | 77 份已验证副本 / 666,955,776 字节，回执 `retention-20261214T135642660988.json` |

未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。LAG 主分支本轮只提交本报告与进度更新。

## 预检与就绪

- 首轮预检直接用 `scripts/notebooklm_producer.py preflight --limit 20`，响应存 `preflight.json`（唯一候选清单）。当日 claim 计数 0。
- 公共库选题清单 `library-order.json`（07:17 由 Operator 生成）指纹与目录一致（`5101d048…`），因此 `order=library`，按清单顺序领取；本轮 20 条依次为 `6LghrXs-Zlw`、`X8nnCPl_uwc`、`jNzJpISSPYs`、`s1JOSbUR6KE`、`Tmt5v0bL1-Y`、`jV-DZqdKlnE`、`gk2qdZNdpdo`、`0x_lIq3FEQE`、`Dg251Z45avA`、`8qnon5buKL8`、`eSB29qx6sWw`、`qLjBENfVsCM`、`z0-ddTqz0XE`、`3_0XKYNWK8A`、`BV41WqouRrc`、`gXilr5C9MZs`、`kh5943JFty4`、`HvUn1XOURk4`、`RYp_hjvqbHk`、`Hskhx4Kxmrk`。
- 就绪检查（不耗 claim）：headed Chrome + 隔离画像 `~/.local/state/learn-about-games/browser-profile`，CDP 9223，`LAG_BROWSER_TTL_SECONDS=43200`，`--disable-features=LocalNetworkAccessChecks`。首屏要等约 2 分钟（08:41 采样时 `Loading Notebook...`），壳层到位后 Studio 面板 true / 9 个新建按钮 / 892 卡，deck「立即生成」可用，Chat composer 可用 → `available`。证据 `browser-readiness.json`。

## 运行分段与中断

| 分段 | 时间 | 结果 |
| --- | --- | --- |
| 1 | 07:46–09:36 | 7 条 claim；第 8 条在 claim 前被 `studio_unavailable` 拦下（面板 0 卡，reload 无效），驱动按设计停批，未耗 claim |
| 2 | 09:55–10:33 | 重开浏览器后 2 条 claim；再次 `studio_unavailable`（现在看是面板在本分本连续生成后不再渲染） |
| 3 | 10:35–13:44 | 运行级监督脚本按「面板不渲染就重开浏览器」循环，补完剩余 11 条 claim，止于 `daily_limit_reached` |

- 三个分段合计 20 次 claim，账目闭合：无 `generating` 孤儿。
- 09:50 我把承载后台等待循环的任务停掉，进程组连带关掉了自己刚启动的 Chrome（该时刻无在跑条目，未丢 claim）；09:53 重开后继续。这是本轮的自伤事件，记录在此以便后续复用脚本时避免用任务级 kill 关浏览器。
- 浏览器自身 TTL 未再成为阻塞（显式 43200 s）。真正的复发问题是 **Studio 面板在连续生成若干条后不再渲染**（`panel=false`、`createButtons=0`），reload 与 reopen 页面都无效，重开浏览器才恢复；驱动把它当 `studio_unavailable` 停在 claim 之前，属于正确的安全停止。

## 失败归类（9 条，均按技能记 failed，未自动重试）

- `export` ×3：`Tmt5v0bL1-Y`（`MINDMAP_FAIL: no mind-map viewer frame appeared`）、`Dg251Z45avA`（`nblm-export-deck.cjs` 超时）、`RYp_hjvqbHk`（`nblm-export-deck.cjs` 失败）。三条的产物卡都已生成并读出（信息图/导图/演示文稿卡在位），失败发生在导出动作。
- `isolate-source` ×4：`jV-DZqdKlnE`、`8qnon5buKL8`、`BV41WqouRrc`、`gXilr5C9MZs`。多发生在重开浏览器后的首条，隔离循环拿不到稳定页面。
- `summary` ×1：`3_0XKYNWK8A`（`nblm-extract-answer` 未达最小条数）。
- `generation` ×1：`Hskhx4Kxmrk`（`stacked_bar_chart card was not ready after 2700s`，同期面板再度 0 卡）。
- 失败条目的产物仍留在工作本，未删除；重跑需要本人显式授权（技能规定 failed 不自动重试）。

## 交付与合同

- 11 份 ready 全部写入 AI-Life-Mentor `notebooklm-resources/`，逐份 `git show origin/main:<path>` 回读字节并比 sha256，11/11 一致。
- 合同复核 11/11：`contract_version=2`、`producer_status=ready`、`content_summary`/`boundary`/`source.url` 非空、三项资产 https 链接齐全、思维导图 `expansion_verification.method=notebooklm-viewer`、`observed_depth` 3–4、`collapsed_node_count=0`。
- 第 1 条（`6LghrXs-Zlw`）生成与上传都成功，只在推送步骤 `fatal: unable to access … port 443` 超时失败；同一提交 `e6d4ab2c` 被第 2 条的推送一并带上远端，最终 11/11 在 `origin/main` 上可回读。

## 网络与代理（本轮唯一改动的共享状态）

- 本机直连 `github.com:443` 间歇失败（`Failed to connect … after 75012 ms`、`SSL_ERROR_SYSCALL`），经 `127.0.0.1:7897` 代理则立即成功。
- 为了让仍在运行的跑批进程把交付做完，我在 **AI-Life-Mentor 仓库本地** 设了 `http.proxy`/`https.proxy = http://127.0.0.1:7897`（`.git/config`，不进提交、不改全局、不碰 LAG 仓）。后续第 2 条起交付一次成功。
- `automation/prune-delivered-notebooklm.py` 首跑因同样的直连超时（`git ls-remote` 30 s 超时）拒绝删除、保留全部媒体；加 `http(s)_proxy` 环境变量重跑后完成清理。清理只会删「远端可证明取回」的副本。
- 待本人定：这个仓库本地代理配置是否保留（保留则后续自动化不再卡推送；不保留需改用命令级环境变量）。

## 视频阶段

- `media_policy.video.enabled = true`，按技能执行 `node automation/run-learning-video-batch.mjs --max 20`，注册器 `next` 返回 `{"status":"no_candidate"}`。
- 原因（已核实，不是通道失败）：Mentor 计划 `learning/plan.json` 当前只有 1 条材料（Venba 叙事，`2026-1108-0811-narrative-expression.json`），且它已有视频记录；`PWE-Harness` 在 **2026-12-14 00:15 的 `ce72f8a`** 把「按最近入库补选」的兜底去掉，私人视频只认计划点选。技能同样规定「没有候选就结束视频阶段，禁止改按最近入库顺序填满配额」。
- 所以今天的 11 份新资源没有自动变成视频；要出视频，需 Life Mentor 把材料写进计划（或本人点名），本轮不代填、不绕过。

## 未修的缺陷与下一步

- Studio 面板在连续生成后整体不渲染：重开浏览器可恢复，但没有任何自适应等待能避免；建议后续在驱动里把「面板 0 卡」当成浏览器级重启信号，而不是当作条目失败处理。
- `isolate-source` 在刚重开浏览器时成功率低；可考虑在隔离前显式等待来源面板首个 checkbox。
- 失败 9 条的重跑、以及工作本 934 卡是否轮换，留待本人决定。

## 证据

- 批次报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261214T0740-scheduled/batch-report.json`
- 预检原始响应：同目录 `preflight.json`
- 就绪证据：同目录 `browser-readiness.json`、`probe-studio*.json`、`probe-deck*.json`、`probe-chat*.json`
- 驱动日志：同目录 `batch.log`、`batch-resume.log`、`batch-resume2.log`、`video.log`
- 清理回执：`~/.local/state/learn-about-games/notebooklm-daily/retention-20261214T135642660988.json`
- 逐条条目目录：`~/.local/state/learn-about-games/notebooklm-daily/runs/2026-12-14T*`
