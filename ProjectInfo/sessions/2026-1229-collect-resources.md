# 2026-12-29 收集端：3 次 claim 全在 import-source 失败；工作本达到来源数量上限，余 17 次未领

决策：無涘（既有长期授权）｜记录：DSH（scheduled collect-resources-about-game）

| 项目 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单 07:10 更新），候选 2454，当日 claim 0，剩余 20；保存原始 `preflight.json` 后按固定顺序处理 |
| 图文 | 3/20 claim；ledger **ready 0、failed 3、skipped 0、remaining 17**；串行、失败不自动重试 |
| 失败 | 3 条全部在 claim 后于 `import-source` 失败；`nblm-add-youtube.cjs` 报 `STEP1: no dialog` |
| 停批 | 连续 3 条同阶段失败，触发既有连败保护 `repeated_stage_failure`，未领取余下 17 条 |
| 根因 | 只读诊断确认页面显示「此笔记本已达到来源数量上限。升级」，添加来源按钮 `disabled=true`，可见对话框 0；来源面板 501 个复选框。不是生成额度提示 |
| 独立核对 | 0 条可核对（`ready_audited=0`、`problems=[]`、`all_ok=false`） |
| 视频 | `no_candidate`（0 ready / 0 failed）：计划仅 Venba 且已有 ready 视频记录；探针通过，next/batch 均无候选 |
| 清理 | `prune-delivered-notebooklm.py --apply`：**0 份移除 / 0 allocated bytes / `issues=[]`**；回执 `retention-20261229T074827928174.json` |

## 失败明细（未自动重试）

| resource_id | 标题 | 阶段 | 可核查原因 |
| --- | --- | --- | --- |
| `youtube-8aXYkOjNsWI` | Beyond Mobile: Integrating Product Management into AAA Development Teams | import-source | 点击「添加来源」后 2.5 秒未出现对话框（`STEP1: no dialog`）；按钮已禁用，来源数量上限 |
| `youtube-P-WP1yMOkc4` | Improving an Iterative Physics Solver Using a Direct Method | import-source | 同上 |
| `youtube-3vct13OhIio` | The Freedom Fallacy: Understanding "Player Autonomy" in Game Design | import-source | 同上；第 3 条触发 `repeated_stage_failure` 停批 |

三条均由 producer 原子记 `failed` 并保留 `generation_run_id`；**未重试，需本人明确授权后方可逐条 retry**。

## 运行级事件与诊断

- **领取前浏览器就绪检查通过**：已登录（`ULTRA`）、页面 `readyState=complete`、来源面板可编辑（501 个可见复选框）、10 个 Studio 创建控件、1633 张 Studio 卡、演示文稿闸门可用（`immediate generation offered`）、对话 composer 可用；随后三条候选都在 claim 后约 3 秒内于导入阶段失败。
- **只读诊断确认容量上限**：`diag-add-source.cjs`（不点击、不改状态）读到页面文本「此笔记本已达到来源数量上限。 升级」，唯一的「添加来源」按钮 `disabled=true`、`aria-label=添加来源`，可见 `[role=dialog]` 为 0。证据：`diag-add-source.out`、`page-evidence.out`、`probe-studio.json`。
- 昨日末 3 条（`youtube-2VwTVIEge1g`、`youtube-ZR_JBgNEeVM`、`youtube-1-4oEp9iluE`）同样在 `import-source` 报 `STEP1: no dialog`；今日全新 headed 浏览器重启后仍复现，共连续 6 条。说明不是浏览器临时状态。未轮换工作本、未改共享管线。
- supervisor 按保存的预检顺序逐条处理（不重新预检换材料）；`run-item-guarded.py` 本轮未触发中止（三条都未进入来源导入成功阶段）。未出现生成配额或 `quota_block` 提示。

## 视频阶段（可选私人学习）

- 基础批次结束后读取 `learning/plan.json`：`media_policy.video.enabled=true`；计划仅 1 条材料 Venba（`source:https://www.youtube.com/watch?v=2RPdqg5fiz8`），已有 ready 视频记录。
- 只读探针：已登录、`ULTRA`、页面可读，可见且可用的「视频概览」控件 1 个；`learning-video.mjs next` 返回 `no_candidate`；`node automation/run-learning-video-batch.mjs --max 20` 退出 0，日志 `[no-candidate]` 与 `[done] ... "stop_reason":"no_candidate"`。
- 待下载暂存目录 0 项；未领取、未生成、未耗视频额度，未发生配额阻断。证据：`video-studio-probe.out`、`video-next.json`、`video.log`、`video-stage.json`。

## 清理与边界

- 清理前已写完 `batch-report.json`；随后执行 `prune-delivered-notebooklm.py --batch-dir <本轮 runs 目录> --apply`，rc=0，移除 0 份 / 0 allocated bytes，`issues=[]`，回执 `retention-20261229T074827928174.json`（`prune-result.json` 记录摘要）。失败项、未交付产物、报告、账本、审计 JSON 与浏览器资料保留。
- 未写 PKM、未建 Issue、未触发 Daily Check-in、未发布收集内容到公开网站；`ready` 仅为持久化队列运输态。未修改共享收集管线、未创建新排程、未新增付费服务。
- 收尾后关闭隔离 headed Chrome，无残留采集进程。

## 待本人决定

1. 工作本 501 个来源已达 NotebookLM 来源数量上限（页面显示「升级」提示）：是否轮换新工作本、拆分或清理既有来源；本轮未轮换、未升级付费。
2. 本轮 3 条 failed 是否授权在解决来源容量问题后逐条 `retry`（需保留旧失败、重新计入 claim）。
3. 昨日 8 条 failed（upload ×2、export ×3、import-source ×3）的重试授权仍待本人决定。

## 证据

- 批次报告：`~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261229T0740-scheduled/batch-report.json`
- 同目录：`preflight.json`、`browser-readiness.json`、`supervisor.log`、`supervisor-state.json`、`final-outcome.json`、`items.ndjson`、`items/`、`diag-add-source.out`、`probe-studio.json`、`page-evidence.out`
- 独立核对：`ready-verification.json`、`verify-ready.out`、`verify-ready.err`
- 视频：`video-studio-probe.out`、`video-next.json`、`video.log`、`video.err`、`video-rc.json`、`video-stage.json`
- 清理：`prune.out`、`prune.err`、`prune-result.json`、`retention-20261229T074827928174.json`
