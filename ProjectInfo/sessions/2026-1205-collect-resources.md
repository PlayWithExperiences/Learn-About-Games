# 2026-12-05 07:40 收集轮（图文 18 + 视频 13）

决策：無涘（既定 07:40 排程）｜记录：DSH（scheduled collect-resources-about-game）

## 结果

- 预检 `ready_to_claim`：目录 2454 条未留痕候选，`remaining_today` 20。
- 图文 claim 20/20：**ready 18，两条 failed**；18 份 ready 全部推到 AI-Life-Mentor `origin/main`，本地 blob 与远端 blob 逐条一致。
- 视频：今日 18 份交付资料中 **13 条 ready**（时长 60.3–80.7 s，Learn API 回读 `ready` 且有 `stream_url`），5 条失败；另有 37 条补库候选被记为 failed。
- 清理：`prune-delivered-notebooklm.py --apply` 0 项（成片登记后驱动已删暂存副本），回执 `retention-20261205T161706972793.json`，`issues: []`。
- 报告：`~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261205T0740-scheduled/batch-report.json`。

## 三条真实阻塞

1. **开工前 Studio 八块创建瓦片全是 `data-disabled="true"`**：原因是来源面板里 0 条选中（上一轮结束留下的状态）。勾选一条来源后八块全部恢复，deck / chat 探针随即通过。
   - `nblm-deck-available.cjs` 对这种状态只报 `slides dialog did not open`，没有指出「瓦片被禁用」，容易误判为配额或页面坏掉。
   - `run-notebooklm-batch.sh` 的就绪检查只看面板和创建按钮数量，也看不出瓦片被禁用。
2. **两条 `isolate-source` 失败**（`e9J9A7EwFpc`、`TnLhP81r45Q`）：导入后的来源卡还停在 URL 占位标题，复选框 `aria-label` 是 `选择“https://www.youtube.com/watch?v=<id>”`，而隔离脚本只认 `<video_id>` 和目录标题两个精确名，匹配 0 条即退出。工作本里现在确实留着这两张 URL 占位来源卡（每条各 1 张），说明导入成功了、只是身份名没对上。
3. **视频阶段在工作本连续跑完 20 条图文后失效**：Studio 面板渲染 0 块创建瓦片，`run-learning-video-batch.mjs` 报 `dialog failed: no video-overview button` 并立刻记账，4 条候选在没有真正提交生成的情况下被记为 failed；第 5 条（`8JP62YQmBZk`）停在 `generating`，重启浏览器核对无成片后按实情补记为 failed。

## 视频的第二个问题（本场操作失误）

- 为了让面板不再失效，用 `video-chunks.sh` 把驱动按 3 条一段、段间重开浏览器来跑；但脚本只设了「达标 15 条」的停止条件，没有停止「同一原因连续失败」。
- 13 条 ready 之后，后面的补库材料在工作本里没有同名来源，驱动按设计把每条记成 failed 并继续下一条，脚本于是继续分段，直到 16:16 手动停掉：**37 条补库候选被记为 `source_not_in_notebook`**。
- 这些记录本身是真的（工作本里确实没有对应来源，生成不了），但注册器此后不会再把这些资源选进视频阶段。要恢复需先导回来源、再经明确授权重做。
- 已停：`pkill video-chunks.sh`，16:15:41 后没有新记录。

## 需要無涘定的事

1. 两条图文失败（`e9J9A7EwFpc`、`TnLhP81r45Q`）是否重试；若重试，隔离脚本需要接受 URL 占位名作为身份别名，否则会再失败一次并再耗一个 claim。
2. 五条视频失败（`McJBdTOzOSY`、`5ZGE_awGGik`、`-JFyAdI_rO8`、`GjGRg5HTfMU`、`8JP62QmBZk`）是否重做；它们没有真正提交过生成。
3. 37 条补库视频记录如何处理：保留，还是先导回来源再逐条授权重做。
4. 是否要我修两处看门狗：①就绪检查识别「瓦片被禁用 / 0 来源选中」；②视频驱动在「连续同因失败」时停批，并把面板 0 瓦片记成运行级 `video_browser_unavailable` 而不是逐条 candidate failed。
5. LAG 主分支是否推送本轮记录（本站点部署仍需另行具体授权）。

## 证据位置

- 预检原始 JSON：`runs/batch-20261205T0740-scheduled/preflight.json`
- 图文驱动日志：`runs/batch-20261205T0740-scheduled/driver.log`
- 视频分段日志：`runs/batch-20261205T0740-scheduled/video-chunk*.log`、`video-chunks-driver.log`
- 视频记录：`~/.local/share/pwe-harness/learn/videos/*-short-20261205.json`
- 工作本来源：137 条；其中 2 条仍是 URL 占位标题（见上）
