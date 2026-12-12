# 07:40 收集端：图文 15+5、视频 16+4（2026-12-12 · 决策：無涘长期授权｜记录：DSH）

本轮是 07:40 定时收集任务。claim 20/20 用尽：**ready 15、failed 5**；15 份全部推到 AI-Life-Mentor `origin/main` 并逐条比对远端 blob 与本地 sha256 一致；15 份思维导图都有查看器「全部展开」层级 3、折叠 0 的证据。视频阶段 16 条 ready、4 条失败（工作本缺来源）。

## 本轮唯一的实质障碍：本机代理隧道间歇中断

- 系统代理指向 `127.0.0.1:7897`，端口一直在监听（mihomo 以 root 运行），但上游隧道反复中断：`curl -x http://127.0.0.1:7897 https://notebook.google.com/` 返回 `000`，Chrome 页面变成 `chrome-error://chromewebdata/`（`ERR_CONNECTION_CLOSED`）。同一时刻直连 GitHub 是 200，所以不是全断网。
- 四个中断窗口：08:16–08:22、09:40–09:54、12:22–12:23、13:47–13:53；每段 1–10 分钟自行恢复。另有多次短断（例如 12:14–12:20）落在条目执行中途。
- 后果一：Studio 面板读不到（`panel:false`、卡片 0），批次按运行级 `studio_unavailable` 停三次（08:16、09:46、12:22、13:47 共四次停止，其中一次在 12:24 恢复后立刻续跑）。这些停止**没有消耗 claim**。
- 后果二：5 条失败里有 4 条是隧道在导出/隔离中途断开造成的假失败：`PK2IYgAsF5o`、`OALHn6W234Y`、`ijLaIZ2acSo`、`ajNSrTprWsg` 都是演示文稿卡已生成、`nblm-export-deck.cjs` 报 `card not found`；`frjgjp__4hk` 是 `isolate-source` 失败。按技能未自动重试。
- 处理：每次停批后等隧道恢复（有界探测，最长 25 分钟），重开 headed 浏览器并核实面板/对话/演示文稿三探针，再续跑。没有重启代理服务、没有新建代理（AUTOMATION_RULES §3/§4）。

## 交付

- 15 份 ready 全部完成远端交付，`origin/main` 依次推到 `04259a1d`。复核方式：`git fetch` 后 `git show origin/main:<path>` 与本地文件 sha256 比对，15/15 一致。
- 4 份的**推送步骤**首次失败（`Error in the HTTP2 framing layer` / `Recv failure` / `SSL connection timeout`），只重跑了交付步骤，没有重新调用 NotebookLM：`0JhyaJP2gSA`、`ZKqu2y8PulE`、`fATEHq4Zv_Y`、`VhTFrp6pfJ0`。
- 独立合同复核（15 份逐条）：`contract_version:2`、`producer_status:ready`、思维导图 `expansion_verification` 齐全且 `observed_depth>=3`、`collapsed_node_count:0`、三项资产 URL 非空、总结/边界非空——0 问题。

## 视频阶段

- 命令 `node automation/run-learning-video-batch.mjs --max 20`，14:32–17:49，20 次迭代：**16 ready（60.2–72.4 s，4.5–9.8 MB）、4 failed**。
- 16 条在 Learn API 回读全部 `ready` 且有 `stream_url`；其中 15 条对应当天 15 份图文材料，另 1 条是 12-11 的 `idGHSezExTs`（来源仍在工作本）。
- 4 条失败都是 `source_not_in_notebook`（工作本 231 条来源）：`Sx_IWZHcqUA`、`_4h5kUrYezQ`、`QpwgBc1PcVQ`、`Fy5f_Gelbp4`。这是材料来源不在工作本，不是配额；把它们重新导回工作本会让工作本更重，仍待本人定。
- 界面用量百分比本轮**没有读到**：没有既有探针，设置对话框尝试只打开了来源面板，未继续试探 UI。整个阶段没有出现任何配额提示。

## 收尾

- 批次报告：`~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261212T0740-scheduled/batch-report.json`（含预检、就绪检查、五个分段、网络中断窗口、交付重试、视频明细）。
- 清理：`prune-delivered-notebooklm.py --batch-dir ... --apply` 删除 105 份已证明可从远端取回的媒体副本（964,468,736 字节），0 issues；回执 `retention-20261212T175154388833.json`。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。

## 待本人定

1. 5 条 failed 是否重试（其中 4 条真实原因是隧道断在导出，卡片还在）。
2. 4 条来源缺失的视频材料是否把来源重新导回工作本（工作本当前 231 来源、800+ 卡片）。
3. 代理隧道反复中断是否要在代理侧排查（本轮未重启服务）。
