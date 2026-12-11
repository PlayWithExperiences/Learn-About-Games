# 收集链系统性修复：探针输出截断与阶段误标（2026-12-11 · 决策：無涘｜记录：DSH）

本人 2026-12-11 说「系统性修复」，针对 07:40 批次到第 3 条就停的阻塞做整类修复，不是只补那一条。

## 根因

`automation/browser/nblm-studio-list.cjs` 用 `console.log` 打印卡片列表 JSON 后立刻 `process.exit()`。写管道是异步的，`process.exit()` 会丢掉还没交给文件描述符的部分。工作本今天到 744 卡，这条 JSON 是 65,760 字节，超过 64 KiB 管道缓冲，于是：

- 管道读到的固定是 65,536 字节，末尾断在多字节字符中间；
- 脚本退出码仍是 0，没有任何错误信号；
- Python 侧 `subprocess.run(text=True)` 先抛 `UnicodeDecodeError`，异常没有阶段名，调用处就把当前阶段当成失败阶段——于是「读不到面板」被写成「生成失败」，还消耗了一个 claim。

同一条命令重定向到文件（写文件是同步的）得到完整 65,760 字节、JSON 可解析，这是定位根因的关键对照。

这类写法在 `automation/browser/` 的 19 个探针里共有 118 处，属于同一类缺陷：任何输出超过 64 KiB 的探针都会静默截断。

## 改动

1. **新增 `automation/browser/lib/exit.cjs`**：`exitNow(code)` 先等 `stdout/stderr` 的 `writableLength` 归零（5 秒兜底）再退出。19 个探针的 118 处 `process.exit(` 全部改为 `exitNow(`，README 记下「本目录不得直接调用 `process.exit()`」的规则。
2. **`automation/run-notebooklm-item.py`**
   - claim 前的卡片列表读取改在 `stage = "studio-read"` 下执行，紧接着的演示文稿探针再切回 `deck-availability`；
   - `run()` 新增 `decode_stage`：子进程输出不是完整 UTF-8 时抛带阶段名的 `StageError`（列表读取传 `studio-read`），不再落到调用处的默认阶段；
   - claim 前被 `chat-availability` 拦住时返回运行级 3（`ITEM_BLOCKED_CHAT`），不再记成一条资源失败。
3. **`automation/run-notebooklm-batch.sh`**：`rc=3` 时从 runner 的 `ITEM_BLOCKED_*` 标记取实际阻塞点，分别报 `deck_unavailable` / `studio_unavailable` / `chat_unavailable`；今早把读不到面板报成 `deck_unavailable`，把排查带偏了。
4. **`automation/prune-delivered-notebooklm.py`**：清理范围加上本批次的条目目录。条目目录是批次目录的兄弟目录（`runs/<stamp>-item-<video_id>`），旧实现只遍历批次目录本身，所以今早报「0 项」而六份上传副本还在磁盘上；现在从批次目录里的每个 `*.log` 读 `dir=` 行来认定条目目录（要求解析后父目录等于 `runs`、名字符合条目目录格式），删除证据仍是「远端 blob/尺寸一致」，没有放宽。

## 验证

- 单测：`python3 scripts/test_notebooklm_automation.py` 14 项通过（新增 8 项：截断载荷、非完整 UTF-8、claim 前阶段归属、驱动停批命名、清理范围发现）；`node --test tests/automation/browser-exit.test.mjs` 4 项通过（含一个大于 64 KiB 的真实管道写入；同一 fixture 换回 `process.exit()` 时只收到 65,536 字节且无法解析，说明这条测试确实能抓住回归）。
- 真机：15 分钟 TTL 的 headed Chrome 上跑同一条被管道读取的命令，输出 66,144 字节、751 卡、JSON 完整可解析；来源列表 210 条、演示文稿/对话探针正常。
- 端到端：修复后跑 `run-notebooklm-batch.sh 1` 处理 `youtube-idGHSezExTs`——claim 前读卡 751 成功、claim、导入来源、中文总结、三项资产、思维导图「全部展开」层级 4 折叠 0、发布 `ready`；只有推送阶段撞上 github 断线，按交付步骤单独重推后远端 blob 一致。
- 清理：同一批次目录再跑 `--apply`，共清理 21 份已验证副本、191,004,672 字节（回执 `retention-20261211T115645503452.json` 与 `retention-20261211T123738435055.json`）；失败条目 `youtube-1ZbqYXyW74s` 的文件一并保留。

## 今天批次的结果（修复前后合并）

- claim 4/20：ready 3、failed 1；3 份都推到 AI-Life-Mentor `origin/main` 且本地/远端 blob 一致。
- 视频阶段 3 ready、17 failed（1 条等卡超时，16 条工作本无同名来源）。
- 剩 16 个 claim 未用。

## 仍未做（需本人定）

1. **16 条视频材料**工作本里没有同名来源，要做得先把来源导回工作本；这会给已经 751 卡 / 210 来源的工作本再加来源，是否值得由本人定。
2. 视频注册器把「来源缺失」记成 `generation` 失败，与真正的生成失败混在一起；要不要加一个 `skipped` 类目属于 PWE-Harness 的状态语义改动，本轮没动。
3. `nblm-capture-deck.cjs`（页面资产取回 PPTX）今天两次返回 1，都回退到「更多 → 下载」成功；未查根因，未改。
4. `youtube-1ZbqYXyW74s`（职业倦怠）停在 `generation` 失败，实际三项资产已在工作本里，是否重试需本人授权。
5. 17 条视频失败是否重做，需本人授权。

## 推送与部署

- 修复提交 `501e751`（只含本轮自动化代码、测试与本场记录），已推 `origin/main`。
- 部署工作流 run 48715343360 **success**（build 与 deploy 都成功），Pages 部署 sha `501e751` 与提交一致；线上首页 HTTP 200，`/resources/` HTTP 200 且返回真实目录内容（页面约 13.8 MB，本次抽样在 120 秒上限内只收到 5–6 MB，属传输速率问题，不是内容或状态错误）。
- 同一轮汇总报告里也记了这次修复：`~/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261211T0740-scheduled/batch-report.json` 的 `pipeline_fix` 段。
