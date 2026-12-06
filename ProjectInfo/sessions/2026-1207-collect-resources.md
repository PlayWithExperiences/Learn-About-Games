# 2026-12-07 07:40 收集端：运行时沙箱阻断，未消耗 claim

决策：無涘（既有每日任务）｜ 记录：DSH（无人值守）

## 结果

本轮没有产出，也没有消耗配额：预检 `ready_to_claim`（2454 个候选，今日 20 次 claim 全未用），但在第一次 claim 之前停止。停止原因是运行环境，不是候选、登录或 NotebookLM 故障。

## 阻塞点

本会话的文件沙箱是 `workspace-write`，只允许写 Learn-About-Games 工作区。收集链路必需的三处写入全部被拒：

1. **状态目录** `~/.local/state/learn-about-games/notebooklm-daily`：ledger、每日 20 次 claim 计数和运行记录都在这里。`mkdir` 返回 `Operation not permitted`。
2. **隔离浏览器画像** `~/.local/state/learn-about-games/browser-profile`（1.5 GB，含 NotebookLM 登录态）：写入被拒，headed Chrome 无法启动。技能要求 headed，headless 会被 NotebookLM 以 `location=unsupported` 拦截。
3. **交付仓** `AI-Life-Mentor/notebooklm-resources`：ready JSON 必须写进该仓并从 `origin/main` 推送、回读 blob。写入被拒，交付不可能完成。

以 `danger-full-access` 重试同一命令被拒：`sandbox escalation requires approval, but no approval channel is available`。`dsh headless --help` 也因写 `~/.dsh/profiles/headless/cordis.yml` 报 `EPERM`，说明子进程同样受限，用外层脚本启动绕不过去。

## 没有做的变通

没有把状态目录、浏览器画像或交付仓改到工作区内。状态目录搬家会让本轮 ledger 与既有 500 条记录分叉：未来轮次看不到本轮的 claim 与失败，次轮可能重复领取，每日上限也会失真。交付仓同理，克隆后推送等于在未授权的情况下改动交付路径。这属于共享管线变更，超出本任务授权。

## 证据

- 预检原始 JSON：`ProjectInfo/evidence/2026-1207-collect-blocked/preflight.json`
- 本轮完整报告：`ProjectInfo/evidence/2026-1207-collect-blocked/batch-report.json`
- 本轮 claim 消耗 0，NotebookLM 调用 0，外部 API 费用 0。

## 留痕范围

只新增本文件与 `evidence/2026-1207-collect-blocked/`。`ProjectProgress.md` 与另外 27 个文件带着其他会话的未提交改动，本轮没有改它们，避免把别人的改动混进本次提交。

## 下一步

给这个 07:40 定时任务（`dsh:collect-resources`）放宽为 `danger-full-access`，或至少放行上述三个路径，然后原样重跑本任务；本轮没有留下需要清理的 claim 或半成品。放宽权限属于共享配置变更，需本人确认。
