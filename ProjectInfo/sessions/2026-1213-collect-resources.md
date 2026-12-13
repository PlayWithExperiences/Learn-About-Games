# 2026-12-13 07:40 收集端自动化：图文 15+5、视频 11+13

决策：無涘长期授权（既有 07:40 定时任务）｜记录：DSH

## 结论

- 预检 `ready_to_claim`（候选 2454、返回 20、`remaining_today=20`、`claimed_today=0`）。claim 20/20 用尽：**ready 15、failed 5**。
- 15 份 ready 全部推送到 AI-Life-Mentor `origin/main`，逐份用 `git show origin/main:<path>` 比 sha256 一致（15/15，0 问题）。合同复核 15/15 无问题（contract_version=2、producer_status=ready、思维导图查看器「全部展开」深度 ≥3 且折叠 0、四项资产 URL 齐全）。
- 视频阶段：20 次迭代 = **11 条 ready**（62.1–73.4 s，4.7–13.1 MB，Learn API 回读 `ready`）+ **9 条 `source_not_in_notebook`**；另有 4 条因页面状态缺陷失败（见下）。无配额提示。
- 清理 105 份已验证副本 / 930,267,136 字节（回执 `retention-20261213T155919866045.json`），0 issues。
- 未创建 Daily Check-in、未写 PKM、未建 Issue、未发布网站内容。

## 图文阶段：三段跑完，两个运行级阻塞

1. **07:41–10:47 首段（10 claim）**：正常出图 7 条；第 5、9 条（`Spider-Man Miles Morales`、`Spider-Man traversal`）Studio 出现**服务器端失败卡**「error 信息图生成失败」「error 未能生成演示文稿」，思维导图成功，缺两项必需资产。
   - 运行器的 `classify_cards` 只在失败行**不曾在基线出现**时判失败（`not known.get(parsed, 0)`）；本工作本里这两行错误卡早有多份重复，新失败被吞掉，于是空等 2700 s。本轮按实际阶段 `fail` 并终止等待，省下每次约 30 分钟。
   - **管道缺陷已确认未修**（本轮不改共享管线）：需要按「本次新增失败行的份数」而非「键是否存在」判断。
   - 10:46 浏览器被**自身 1 小时 TTL** 关闭（驱动 `restart_browser` 未传 `LAG_BROWSER_TTL_SECONDS`，launch.cjs 默认 3600 s）：第 10 条 `isolate-source` 失败，第 11 条 `studio-read` `fetch failed`，驱动按 `studio_unavailable` 停批且未消耗 claim。**不是代理隧道中断**（当时 `curl` 走 7897 对 github/notebooklm 均 200）。
2. **10:48–13:55 次段（10 claim）**：headed 浏览器以 `LAG_BROWSER_TTL_SECONDS=43200` 重开，三探针复检通过后重跑，10 条全部走完。第 15 条（Spider-Man 动画）同样信息图服务器端失败；第 17 条 `summary` 阶段 `EXTRACT_FAIL: expected at least 12 answer(s), saw 11`。
3. 5 条失败归类：**3 条同题材服务器端信息图/演示文稿失败**（均为 Marvel/Spider-Man 讲座）、**1 条摘要抽取失败**、**1 条隔离来源失败**（浏览器 TTL 所致）。按技能未自动重试，重跑需本人授权。

## 交付与网络

- 本 shell 无 `http_proxy/https_proxy`：`git` 直连 github 会 75 s 超时。交付脚本因此**间或**失败（5 次），但它每次会把 inbox 里所有未交付 ready 一并推送，后续成功交付即自动补齐；最后一份 `2026-1213-1350-design-fundamentals.json` 用**仅对单条命令生效**的 `http(s)_proxy=127.0.0.1:7897` 重跑交付步骤完成，未改任何共享 git 配置，未重新调用 NotebookLM。
- 图片与产物的上传/回读都走 sha256 比对（图床 200 + 远端字节等于本地）。

## 视频阶段：一次页面状态缺陷，4 条记录被白白失败

- 第一次启动（13:56）每个候选都在 `dialog failed: no video-overview button` 立即失败。根因：Studio 面板停在某个产物查看器里（页面按钮只剩 `edit/play_arrow/share`），「视频概览」入口不在页面上；`nblm-studio-list --reload` 重载后按钮恢复（`videocam 视频概览`）。
- 立刻止损：杀进程后发现 3 条已记 `failed`、1 条停在 `generating`（`oXZTz3oR30A`）；按合同把后者用真实原因记 `failed`（不删除记录、不伪造）。
- 重启后 20 次迭代：**11 ready、0 对话框失败**。9 条 `source_not_in_notebook` 是工作本（251 来源、881 卡）没有对应来源的旧材料，与 2026-12-12 同类。
- **债务**：`Dm24XyRPMwg`、`OBusUGlnmWI`、`QIy6azKY3x0`、`oXZTz3oR30A` 四条视频记录（均为本轮 ready 资源，来源就在工作本里）因该缺陷记成 `failed`；注册器没有 reset 动作，且 `next` 按 resource_id 跳过已有记录，所以这 4 条需本人授权重置记录后才能重跑。

## 未做与待定

- 5 条图文失败是否重跑（技能要求显式授权）；4 条视频记录是否重置重跑。
- 工作本已 881 卡 / 251 来源，读卡与面板渲染明显变慢（导图 25 分钟级），是否轮换或拆分工作本待定。
- 失败卡识别的基线计数缺陷（上面第 1 点）、视频阶段在提交前没有「确保 Studio 处于列表态」的前置检查（第 2 段）都还没修。
- 未启用/未改动任何排程、技能、共享管线。

## 证据

- 报告：`~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261213T0740-scheduled/batch-report.json`
- 同一目录：`preflight.json`、`browser-readiness.json`、`probe-studio*.json`、`batch.log`、`batch-resume.log`、`video.log`、`video2.log`、`build-report.py`
- 清理回执：`~/.local/state/learn-about-games/notebooklm-daily/retention-20261213T155919866045.json`
