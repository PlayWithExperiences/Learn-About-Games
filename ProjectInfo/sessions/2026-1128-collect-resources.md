# 2026-11-28 07:40 收集批：新本跑通，图文 16 / 视频 12

决策：無涘（既有 07:40 例行与 11-25「视频与图文同量」决定）｜执行与记录：DSH

## 结果

- **图文**：claim 20/20，`ready` 16 且远端 blob 全部核对一致；failed 4，全部停在 upload（3 次 HTTP 500、1 次 SSL EOF），资产已在本地导出但未上传。
- **视频**：12 条 `ready`，Learn API 回读都有 stream；failed 4（2 条平台报「未能生成视频概览」，1 条成片已生成但登记超时，1 条本机通道中断未发出请求）。
- **新工作笔记本 `a136176d` 首次端到端跑通**：导入来源、隔离、三类资产、导图全部展开、导出、上传、交付都成功，11-27 轮换的目标达成。

## 今天挡路的四个缺陷与修法

1. `automation/run-notebooklm-batch.sh`：就绪判据把「Studio 面板已挂载」误当成「至少有一张成品卡」。新本 0 张卡，判据永远为假，claim 前就被拦成 `browser_unavailable`。改为「面板在且有创建控件」，并忽略 `nblm-studio-list` 在空卡时的退出码 1。
2. `automation/browser/nblm-deck-available.cjs`、`nblm-generate-artifact.cjs`：页面刚加载时首次点击会落在未就绪按钮上，弹窗不出现。改为未出现时补点一次并延长轮询；配额语义不变。
3. `automation/publish-notebooklm-resource.sh`：远端前进 + 共享工作树有他人未提交改动时，`rebase` 拒绝执行导致交付失败。改为无重叠时 `rebase --autostash`，有重叠或待推范围含其他会话提交时，改用临时工作树只推送本轮的 inbox 文件。另外修了 zsh 里 `local path` 会把 `PATH` 清空的问题（`mktemp` 因此报 command not found）。
4. `automation/run-learning-video-batch.mjs`：卡列表轮询的 CDP 超时和「登记器拒绝 fail」都会整批崩掉。改为超时后继续轮询、`fail` 被拒只记日志。

## 手工补做的两条

- `youtube-_l8t2o0X_3k`、`youtube-iSncDVr-J7A`：交付步骤失败后只重跑交付，没重新调用 NotebookLM。前者远端 blob `5a9257fa`，后者远端回读一致。
- 视频 `youtube-Aa4U64DHpY0`、`youtube-yfrwQnqwPps`：驱动中断后按同一成片补导出注册（卡片来源逐一核对一致）。

## 待本人决定

- 4 条 upload 失败的图文、视频 4 条失败项是否重试（含 `youtube-ORyofuPlvJ4`：成片《爆款游戏《太空狼人杀》的TikTok运营拆解》已生成且来源核对一致，只是登记为 failed，补交付要用同一成片）。
- 视频队列的旧材料在轮换后新本里没有来源，`next` 仍会把它们挑出来并在来源核对阶段失败。要么生成前把该条来源导入新本，要么用旧本专门做视频。

## 边界与留痕

- 本轮报告：`~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261128T0740-scheduled/batch-report.json`（日志同目录）。
- `prune-delivered-notebooklm.py --apply` 实跑：无 `publisher-clone`，计数 0。条目目录里的媒体副本不在该工具扫描范围内，本轮未删（约 2 GB），失败条目更应保留。
- `ProjectInfo/ProjectProgress.md` 里有 11-25～11-27 三段他人未提交的记录，本轮没有提交该文件，避免混入；今天的结论放在本文件。
