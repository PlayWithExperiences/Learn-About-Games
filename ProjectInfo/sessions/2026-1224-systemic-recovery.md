# 2026-12-24 系统性修复：1417 卡工作本读卡/导图导出超时、短核验回答漏计、连败保护跨调用重置

决策：無涘（「为什么失败了，系统性修复」）｜执行与记录：DSH（直接会话）

## 结论

今天收集批次 9 次 claim 全部失败不是工作本里的卡片没生成，也不是配额不足。三条独立缺陷叠加：

1. **浏览器适配器的 CDP 命令超时过短且级联**：单条 `Runtime.evaluate` 硬编码 45/60/90 秒；工作本涨到 1417 张卡后，信息图导出结束、关闭查看器或重载页面后的首次读卡需要 150–165 秒。首次读取超时后页面仍在渲染，紧接着的导图导出再超时，形成「8 条导图导出超时 + 下一候选 claim 前 Studio 读取超时」的循环。
2. **短核验回答被旧计数条件漏掉**：`nblm-ask.cjs` / `nblm-extract-answer.cjs` 把「回答」限定为包含 `来源边界` 且超过 800 字的长摘要。`youtube-6CrX9B3HQAw` 的 Fallout 来源核验其实已经得到 1,344 字肯定回答（“是的，来源明确提到了 Fallout…”），但不含 `来源边界`，ask 等到 300 秒超时、extract 仍数不够 12 条，于是 valid item 被记成 summary failed。该条目摘要本身已成功写出，失败发生在核验问题。
3. **同阶段连败保护无法跨 driver 调用计数**：`fail_streak` 只是 `run-notebooklm-batch.sh` 的进程内变量。每次下一个候选在 claim 前遇到 Studio 读取超时（rc=3、不耗 claim），supervisor 重启脚本后连败计数归零；实际上午已连续 3 个、全天 8 个导出失败，`STOP_AFTER_REPEATED_FAILS=3` 一次也没触发，最后靠操作者 09:54 主动停批。

本次只改共享管线、测试与说明；**不自动重跑上午 9 条已记 failed 的候选，不改已有 ledger/ready JSON，不消耗新 claim**。

## 修复内容

### 1. 统一 CDP 命令超时，按大工作本放宽并保留上限

- 新增 `automation/browser/lib/cdp-timeout.cjs`：默认 **240,000 ms**，可用 `LAG_CDP_COMMAND_TIMEOUT_MS` 覆盖（钳制 1,000–600,000）。240 秒而不是 180 秒，是因为修复复测时读列表耗时 150–165 秒，180 秒余量不足。
- 15 个 `nblm-*.cjs` 与 `asset-capture.cjs` 全部改用该默认值，不再各自写死 45/60/90 秒。
- 导出适配器调用 `nblm-studio-list.cjs` 的 `execFileSync` 上限改为 `3 × DEFAULT_CDP_COMMAND_TIMEOUT_MS`（原 120 秒）。
- `automation/run-notebooklm-item.py` 同步放宽外层进程上限：读卡 480→660 秒、强制重载 660→900、ask 400→700、deck/chat 探测 120–180→360、import 400→600、导出 900/600→1200–1800 等，避免外层早于适配器自己的超时把进程杀掉。
- 没改业务语义、数据格式、并发 1 与零自动重试。

### 2. 短核验回答纳入 ask/extract 的同一计数体系

- 新增 `automation/browser/lib/chat-answers.cjs`，共享选择器：
  `[class*="message-content"][class*="to-user-message-inner-content"]`（只数助手卡片，排除用户消息）。
- `nblm-ask.cjs` 与 `nblm-extract-answer.cjs` 都从该模块取选择器；ask 的基线、after 计数与 extract 的条数/最新回答不再依赖 `来源边界` 或 800 字门槛，二者始终数同一集合。
- `nblm-extract-answer.cjs` 新增 `--min-length=N`（默认 800）：摘要调用仍要求 800 字下限；核验调用传 `--min-length=1`，所以“来源未提到”这类短拒绝也能被抽取和判定。稳定判定仍要求条数达标、连续三次长度不变。
- `run-notebooklm-item.py` 的 `ask_single_source()` 增加 `min_length=800` 参数，摘要沿用 800，Fallout 核验传 1；extract 外层超时 600→900。

### 3. 同阶段连败计数跨 driver 调用持久化

- 新增 `automation/fail_streak.py`：以北京时间日期、stage、count 三个字段保存最小状态（不含题目、来源或凭据）；不同日期、损坏或非法文件回到干净状态。
- `automation/run-notebooklm-batch.sh` 在启动时读取 `$STATE_DIR/batch-fail-streak.json`（可用 `LAG_FAIL_STREAK_FILE` 覆盖），每个已 claim 条目失败时写入更新，成功时清零；如果持久计数已达到 `STOP_AFTER_REPEATED_FAILS`，在打开浏览器或领取下一条之前直接输出 `BATCH_STOP repeated_stage_failure ... (persisted)` 并退出。
- 这样 claim 前的 Studio 阻断不会再把同阶段连败计数重置；再遇同样情形时第 3 条导出失败后，下一次 driver 调用不会再消耗第 4 个 claim。

## 验证

### 离线回归

- `PYTHONPATH=scripts:automation python3 -m unittest discover -s scripts -p 'test_*.py'`：**108 tests OK**（含新增 `scripts/test_fail_streak.py` 5 项）。
- `node --test tests/automation/*.test.mjs`：**22 tests OK**（含新增 `notebooklm-chat-answer.test.mjs` 4 项、`notebooklm-cdp-timeout.test.mjs` 3 项；另有原有 16 项离线 DOM fixture 与 5 项发布/退出码测试）。
- `npm test`（vitest）：**28 files / 276 tests passed**（含新增 `tests/lib/notebooklm-failure-recovery.test.ts` 包装 2 项；原 isolate DOM fixture 因新 require 已同步补桩）。
- `npm run check`：**0 errors / 0 warnings**（4 hints）。
- `bash -n automation/run-notebooklm-batch.sh` 通过；所有 `automation/browser/*.cjs` 与 `lib/*.cjs` 通过 `node --check`。
- 连败持久化真机路径（不耗 claim，仅临时状态文件）：预置 `{"date":"2026-12-24","stage":"export","count":3}`，运行 `LAG_FAIL_STREAK_FILE=<tmp> bash automation/run-notebooklm-batch.sh 1`，rc=0，立即输出 `BATCH_STOP repeated_stage_failure stage=export count=3 (persisted)`，未调用浏览器/预检/claim。输出见 `diag3/guard-test.out`。

### 真机只读验证（同一工作本，1417 卡、429 来源，未生成新内容）

- **修复前复现**：在 11:38 用隔离 headed Chrome（CDP 9223，同一 1417 卡工作本）导出已有信息图（成功 12.80 秒）后立刻导出已有思维导图，122.66 秒后失败：`MINDMAP_FAIL: cdp timeout Runtime.evaluate`。之后 `nblm-studio-list --json --reload` 也在 72.12 秒超时。诊断文件：`diag/image.*`、`diag/mindmap.*`、`diag/studio-after-fail.*`、`diag/studio-after-reload.*`。
- **修复后同链路**：以默认 180 秒中间验证及最终 240 秒代码复测，均成功：
  - 信息图导出约 13 秒成功后，导图导出 200.55 秒（中间版）/ **168.29 秒（最终版）**成功；最终输出 `DEPTH_BELOW_ROOT: 3`、`expandAffordances: 0`、`renderStable: true`、`counts:[114,114]`、PNG 2664×6053 / 1,008,355 B。见 `diag3/image.out`、`diag3/mindmap.out`、`diag3/mindmap.png`。
  - 单独读 Studio 列表：150.45 秒成功（返回 1417 卡、panel=true）；强制 `--reload`：165.26 秒成功（1417 卡、reloaded=true）。见 `diag2/studio-after-export.*`、`diag2/studio-reload.*`。
- **短核验回答真机核对**：在已打开会话的 DOM 上只读检查，新选择器得到 **10 条助手卡片**（旧过滤条件 9 条），并看到 6CrX 的 1,344 字 Fallout 回答。用现存 `summary.txt`、`boundary.txt` 与该回答调用 `--suspect-verdict`，结果 `terms:["Fallout"], passed:true, reason:"source confirms with verbatim mention: Fallout"`。另运行真实 `nblm-extract-answer.cjs --min-count=10 --min-length=800`（不发问）成功抽取最新摘要（8,363 字），证明新计数与稳定/长度闸门可实际读写。见 `diag2/answer-selector-check.json`、`diag3/verify-answer.json`、`diag3/verify-verdict.json`、`diag2/extract-newest.*`。
- 真机诊断期间没有向 NotebookLM 发送新问题、没有领取/生成/发布；浏览器已关闭。

## 修改文件

- 新：`automation/browser/lib/cdp-timeout.cjs`、`automation/browser/lib/chat-answers.cjs`、`automation/fail_streak.py`
- 改：15 个 `automation/browser/nblm-*.cjs`、`automation/browser/asset-capture.cjs`、`automation/run-notebooklm-item.py`、`automation/run-notebooklm-batch.sh`、`automation/browser/README.md`
- 测：新 `scripts/test_fail_streak.py`、`tests/automation/notebooklm-chat-answer.test.mjs`、`tests/automation/notebooklm-cdp-timeout.test.mjs`、`tests/lib/notebooklm-failure-recovery.test.ts`；改 `tests/lib/notebooklm-isolate-dom.test.cjs`（仅补新模块桩）

## 尚未做 / 仍需注意

- 上午 9 条已记 `failed` 的条目没有重跑（`retry` 需要逐条授权，且旧失败记录必须保留）。它们的历史状态和今天上午的 `batch-report.json` 均未改。
- 本次验证覆盖了直接失败路径（信息图→导图导出、重载后读卡、短核验回答抽取判定、持久连败停批），**没有执行完整的 claim→生成→上传→发布端到端**；需下一次自然运行或另行授权的重跑来确认全链。
- 工作本仍为 1417 张卡片 / 429 条来源，根因的容量部分没有消失；这次让读取能容忍更大的工作本，但继续无上限增长仍会变慢并逼近 600 秒上限。是否轮换/拆分/清理仍需本人决定。
- 大超时使每条失败前的等待最长增加，但外层和单命令都有明确上限；不会新增自动化重试或并发。
