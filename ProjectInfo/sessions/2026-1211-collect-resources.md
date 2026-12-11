# 收集端：图文 2+1、视频 3+17；744 卡撑爆前端读取（2026-12-11 · 记录：DSH）

本场为 07:40 定时自动化（无人值守、单会话直跑、未委派）。批次目录 `batch-20261211T0740-scheduled`，证据见该目录的 `batch-report.json`。

## 结果

- 预检 `ready_to_claim`：候选 2454 条、返回 20 个，开工前 `claimed_today=0`、`remaining_today=20`。
- 开工前只读就绪检查 `available`：Studio 面板 true、创建控件 9、卡片 738、对话可答、演示文稿可立即生成；未消耗 claim、未生成任何内容。
- claim 3/20：**ready 2、failed 1**，剩 17 个 claim 未用。停止原因是前端读取被截断，不是候选耗尽，也不是配额。
- 2 份 ready 的三项资产都齐；思维导图都有查看器「全部展开」证据：层级 3、剩余折叠 0。两份都在 AI-Life-Mentor `origin/main` 上，本地 `git hash-object` 与远端 `ls-tree` blob 逐条一致。

## 为什么只跑了 3 条

`automation/browser/nblm-studio-list.cjs` 先 `console.log(JSON.stringify(...))` 再 `process.exit()`。工作本的卡片今天涨到 744 条，这条 JSON 变成 65,760 字节，超过 64 KiB 的管道缓冲；写进管道的那部分被截断在 65,536 字节，进程仍以 0 退出。Python 侧读到半截多字节字符，报 `'utf-8' codec can't decode bytes in position 65534-65535: unexpected end of data`。

实测对照：同一条命令重定向到文件得到完整 65,760 字节、可解析 JSON；用管道读只有 40,818 个字符且以断开的字符串结尾。所以这不是 NotebookLM 的生成失败，也不是「没有候选」。

影响：

1. `youtube-1ZbqYXyW74s`（职业倦怠）08:19 领取，总结和三项资产都提交成功，Studio 里 08:32 已能看到它的信息图、导图和「战胜职业倦怠指南」演示文稿，但随后每次都读不到卡片列表，一路超时，记 `generation` 失败，claim 已消耗。按合同不重试（需本人授权）。
2. 下一条 `youtube-idGHSezExTs` 在 claim 前的 Studio 读取上撞同一个错误，没有消耗 claim；驱动把它当 `deck_unavailable` 停批。

没有改共享管线：按 `Director/docs/AUTOMATION-RULES.md` §5，改技能/管线要本人明确批准，无人值守时停在阻塞点并留证。一行修法（`await new Promise(r => process.stdout.write('', r))` 或改用 `process.exitCode` 代替 `process.exit`）留待本人决定，本轮不动。

## 交付

- 第 1 份（`youtube-RYiK-DiWo7k`，07:58 生成）的 deliver 阶段首轮失败：`Error in the HTTP2 framing layer`，随后一次连接 75 秒超时；只重跑 `automation/publish-notebooklm-resource.sh`，第 3 次成功推上 `origin/main` 并回读确认。没有重新调用 NotebookLM，也没有碰其它资源。
- 第 2 份（`youtube-PDUlIxEem2U`，08:18 生成）一次交付成功。
- 全程走交付脚本的临时工作树，只提交该资源文件本身。

## 视频阶段

- 开工前从「设置 → 用量」实读：当前用量 6%（重置 8:38 AM）、每周限额 0%（Dec 18 7:38 AM），没有配额提示。证据 `video-usage.json`。
- 20 次候选尝试：**ready 3、failed 17**。
- ready 3 条：`酷儿投射：如何用情感重构游戏机制`（72.9 s）、`如何通过技能重构跨界做游戏`（78.6 s）、`Battleborn 特效流程`（64.3 s）。Learn API `/api/learn?refresh=1` 回读全部 `status=ready` 且有 `stream_url`；暂存副本按登记成功自动清除，暂存目录已空。
- failed 17 条分两类：1 条 25 分钟没出带该来源的成片（`card_timeout`）；16 条是工作本里找不到同名来源（`source_not_in_notebook`，来源数 210）——这些是往期补库材料，来源已不在当前工作本里，要做得先把来源导回去。都按合同留痕、零自动重做。

## 清理

- `prune-delivered-notebooklm.py --batch-dir … --apply` 跑通：0 项、无 issues，回执 `retention-20261211T095549931383.json`（mentor `aacdf54f`、图床 `9b7aaf7a`）。
- 本轮 6 份上传副本（2 条资源 × 3 件）仍在 `runs/2026-12-11T…-item-*/artifacts/`。工具只遍历传入的批次目录，而条目目录是批次目录的兄弟目录，所以不在它的范围内；这是既有口径，不代表远端核对失败。要不要把条目目录也纳入清理，留给本人定。

## 验证与收尾

- `node --test tests/automation/*.test.mjs`：11 项通过（本轮只改文档与留痕，收集管线未动）。
- 浏览器与驱动进程已收；headed Chrome 用隔离画像、`LAG_CDP_PORT=9223`、`LAG_CHROME_ARGS=--disable-features=LocalNetworkAccessChecks`、`LAG_BROWSER_TTL_SECONDS=43200`。
- LAG 主分支推送 `c1f227a`（只含本轮会话记录与进度段，别人的未提交改动没动），部署工作流 run 48694373488 **success**；Pages 部署 sha `c1f227a` 与提交一致，线上首页 HTTP 200（5,515 B）、`/resources/` HTTP 200（13,839,692 B）。
- 待本人定：①是否批准修 `nblm-studio-list.cjs` 的输出 flush；②失败的 1 条资源、17 条视频是否重试；③16 条来源缺失的材料要不要把来源导回工作本；④条目目录是否纳入 prune。
