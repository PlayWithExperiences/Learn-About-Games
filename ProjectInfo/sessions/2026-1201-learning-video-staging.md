# 会话摘要

## 2026-12-01 02:23 每日视频暂存与 Downloads 清理

记录：Codex（在场摘要）｜ session 01a22da6-1c30-74a3-a44a-29f3afc3138e
trace-user-count: 1
trace-source-sha256: 57ca136232fe195fe91b64d6cb2f2a8efb32bae8fd3a3cad78e7edbfd96a5bf1

### 结论

07:40 视频阶段把下载按视频 ID 放在项目状态目录的 video-downloads 下。归档记录为 ready，且暂存文件与归档视频的 SHA-256 一致后，删除暂存文件。登记失败保留同一源文件。下次批量也会清理重试成功留下的副本。积压达 20 个暂存目录时暂停新增视频。

按归档记录里的同名标题定位实际 MP4，逐个比对 SHA-256。Downloads 删除 18 份，保留 0 份，释放约 136 MB。归档保有 71 个 MP4 和 84 个 JSON。核对了音频和时间记录的文件状态。

### 证据

用隔离 Chrome、本地样片和实际注册器通过成功清理、失败保留、同文件重试、校验不符保留和积压上限验证。三组现有测试共 30 项通过。清理后逐个回读 18 条正式 Learn 视频，分段响应与归档字节一致。回执为 ~/.local/state/learn-about-games/notebooklm-daily/maintenance/downloads-cleanup-20261201T022219671880.json。DSH 定时配置校验值相同。

### 风险

本次用本地样片测试。更新后的实际 NotebookLM 批次尚未运行。

### 下一步

原定 DSH 07:40 任务读取本地更新。改动限本仓库，只在本地提交。

原始对话：/Users/haodong/.codex/sessions/2026/12/01/rollout-2026-12-01T02-09-51-01a22da6-1c30-74a3-a44a-29f3afc3138e.jsonl
<!-- trace-finalize 1bcc282af2799d4720b2615068ce0cf5d97e9ce5d9133ca51a8202da361356f9 -->
