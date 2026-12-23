# 2026-12-23 收集端：图文 5+15，来源核对 4/5（1 条来源误复用待隔离），视频阶段无候选

决策：無涘（既有长期授权）｜记录：DSH（scheduled collect-resources-about-game）

| 项目 | 结果 |
| --- | --- |
| 预检 | `ready_to_claim`，`order=library`（公共库选题清单启用），候选 2454，当日已 claim 0，剩余 20 |
| 图文 | claim 20/20；ledger **ready 5、failed 15**；远端交付 5/5、合同复核 5/5、独立来源核对 **4/5**（1 条误复用，需消费端隔离）；产物远端字节核对 15/15 |
| 视频 | `no_candidate`（0 ready / 0 failed）：计划仅 1 条材料且已有 ready 视频记录；未领取、未生成、未耗视频额度 |
| 清理 | `prune-delivered-notebooklm.py --apply` 成功：清理 99 份已核对副本（35 份 artifact + 64 份 OCR 幻灯片 PNG）/ 401,248,256 allocated bytes，0 issues |

未写 PKM、未建 Issue、未触发 Daily Check-in、未发布网站内容。5 份 ledger-ready 均已推送到 AI-Life-Mentor 的持久化收件箱，但其中 1 份独立来源核对未通过，**不能当作已确认可用的内容**；交付只表示进入待消费队列。

## 预检与就绪

- 07:41 先用只读预检（`preflight --limit 20`）保存 `preflight.json`：候选 2454、`order=library`、当日 claim 0、返回 20 条。
- 开工前复用隔离画像的 headed Chrome，CDP 9223，`LAG_BROWSER_TTL_SECONDS=43200`，`LAG_CHROME_ARGS="--disable-features=LocalNetworkAccessChecks"`。只读探针通过：页面 `ready_state=complete`、正文 179,978 字、徽标 ULTRA、无登录提示；Studio 面板 true、10 个新建控件、1333 张卡（187 张视频卡）、来源面板 402 条；deck 与 chat 可用。证据见 `browser-readiness.json` 与各 `probe-*`、`page-evidence.json`。未消耗 claim。
- 调度驱动的 20 条候选与预检返回顺序一致；最后以 `preflight-after-batch.json` 复核 `daily_limit_reached`（claimed_today=20，remaining_today=0）。

## 驱动过程

- `supervise.sh` 在本机后台运行 20 次 `run-notebooklm-batch.sh 20` 调用，共 20 次 claim（全部当日限额）。运行日志共 20 个 `BATCH_START` 段，其中两段因共享脚本被并行编辑时出现 bash 语法错误而没有 `BATCH_END`；两段都保留了完整 claim 和结果证据。
- **19 次 claim 前 Studio/CDP 读取失败**（`STUDIO_LIST_FAIL: cdp timeout Runtime.evaluate` 或面板不渲染，rc=3、未耗 claim）。supervisor 用同一隔离画像重启 headed Chrome 后继续；19 个被挡候选后来均成功领取，无重复 claim。未改共享管线、代理、账号或端点。
- **运行中共享脚本被并行编辑的观测**：12:04–12:27 期间，其他会话改写了 `automation/run-notebooklm-batch.sh`、`run-notebooklm-item.py`、`finish-notebooklm-item.py`、`prune-delivered-notebooklm.py` 并新增 `artifact_storage.py`（对应随后落库的 `7110350`、`2e9518b`）。本批次在 12:24:39 和 12:38:29 各遇到一次驱动 bash 语法错误（`line 215`、`line 223-224`），超级监督器重启浏览器后重跑；12:27 起驱动日志显示 `storage_mode=legacy`，脚本通过 `bash -n`。本会话没有编辑或回退任何共享管线文件。**本轮的 5 条 ready 全部产生于 12:04 共享脚本开始被改动前（最后一条 10:04:00 ready；相关改动于 12:33、12:58 提交为 `7110350`、`2e9518b`），都为原 legacy/PicGo 图床格式；没有混入 Option 1 的 WebP 或 Google Drive 产物。**
- 会话内未启用重试；所有 failed 由 `run-notebooklm-item.py` 按 producer 接口记录，保留原 claim 和历史。

## 已写入收件箱（5 条，其中 4 条通过来源核对）

清单、导图层深与独立核对行见 `ready-verification.json`；全部 `contract_version=2`、`producer_status=ready`。交付到 AI-Life-Mentor `origin/main`；独立核对在 13:34 取到的远端 tip `e871ff6367ca7c884d776391ae5c6d3198a28fae` 上逐条回读字节，5/5 与本地 ready JSON 一致。LAG 公共主分支随后也有其他会话的新提交，本轮收尾已先 fetch/合并该提交再推送本记录。

| resource_id | 标题 | ready 文件（相对 Mentor 根） | 来源核对 | 导图层深 |
| --- | --- | --- | --- | ---: |
| `youtube-rSk8adHotDA` | Fast, Cheap and Flashy An Indie Art Direction Adventure | `notebooklm-resources/2026-1223-0804-production-iteration.json` | 通过 | 3 |
| `youtube-St2fE049ULI` | Dynamics: The State of the Art | `notebooklm-resources/2026-1223-0829-systems-mechanics.json` | 通过 | 3 |
| `youtube-WS82R3o2dts` | GDC19 Flash Forward: Solving an Invisible Problem: Designing for Color-Blindness in Games | `notebooklm-resources/2026-1223-0854-design-fundamentals.json` | **未通过（误复用）** | 3 |
| `youtube-7R76lTwxjXo` | GDC Plays Superliminal with Pillow Castle Games' Albert Shih | `notebooklm-resources/2026-1223-0928-practitioner-interviews-podcasts.json` | 通过 | 3 |
| `youtube-ixPL360PlT4` | AMA: Accessibility Q&A with Karen Stevens | `notebooklm-resources/2026-1223-1004-collaboration-teams.json` | 通过 | 3 |

- 4 条通过来源核对的 ready：`import-source.reused=false`；3 条导入瞬间为 URL 占位标题，随后解析为正确 YouTube 标题再隔离；另外 1 条直接匹配标题。oEmbed 实际标题与 catalog/ready/source 以及隔离日志一致，摘要或边界出现当前完整标题。
- 5/5 合同字段完整；思维导图均为 NotebookLM 查看器「全部展开」、深度 3、折叠 0、渲染稳定；5 份 PPTX 12–14 页且均有中文页面（OCR 逐份 1,687–2,816 中文字符）。
- 15/15 远端产物（5×3）下载后与 item runner 上传时的 git blob sha1 和字节数核对一致；PNG 均 2720×1530，导图宽 2664；PPTX 可打开。全部本地媒体副本在独立核对后被清理，审计证据是清理后再次下载核对的 `ready-verification.json`。

## 来源误配事件：`youtube-WS82R3o2dts`（必须优先处理）

- 该条在 08:33:20 的 `import-source` 日志为 `{"imported_title":"Solving an Invisible Problem: Designing for Color-Blindness in Games","reused":true}`：它**没有为当前 `video_id=WS82R3o2dts` 新增来源**，而是复用了工作本中已有的同名来源；`isolate-source` 以 `keep_alias` 才保留它。
- 该已有来源由另一个 catalog 条目 `youtube-KbFs9ghIIEI` 在 **2026-12-20 14:00:47** 新鲜导入（`import-source.reused=false`，`imported_title` 相同）；`KbFs9ghIIEI` 随后在 14:12:49 因导图导出 `MINDMAP_FAIL: cdp timeout Runtime.evaluate` 失败并把来源留在工作本。证据：`runs/2026-12-20T140030-item-KbFs9ghIIEI/report.json` 与当日失败 ledger。
- 两个 catalog 条目的 `video_id` 不同，YouTube oEmbed 标题分别是 `Solving an Invisible Problem: Designing for Color-Blindness in Games`（KbFs9ghIIEI）和带 `GDC19 Flash Forward: ` 前缀的完整标题（WS82R3o2dts）。item runner 的 `title_matches` 把“目录标题包含较短来源标题”当作 affix 变体放行，因而没有拦住跨视频 ID 的复用。
- 今日交付的摘要与边界通篇引用较短来源标题，未出现完整 catalog 标题；摘要与产物基于该**已存在的 KbFs 来源**，不能作为 WS82 的已核结果。独立核对判为 `source_attribution_ok=false`。
- **处置**：沿用 2026-12-20 `youtube-7LU0h2mJEtc` 的先例，本会话不改写 producer ledger，不改写已经单条交付的 ready JSON；保留 5/5 的运输状态，但明确把 `notebooklm-resources/2026-1223-0854-design-fundamentals.json` 列为**待消费端 quarantine**，不计入可确认可用的 4 条。需本人决定是否隔离、是否重采；共享 `title_matches` 是否增加视频 ID/年份等硬校验另行授权，不在本轮修改。
- **同日第二例复用（已失败、未交付）**：`youtube-lv3YqqWs0qU`（Pode, a Rose Painted Adventure）10:19:16 的 `import-source` 亦为 `reused=true`，复用了 12-22 已 ready 的 `youtube-ZLw6Mx5VgaM`（GDC19 Flash Forward: Pode, a Rose Painted Adventure，ready 08:52:03）留下的同名来源；两 ID 的 oEmbed 标题不同。该条在 `export` 因导图展开后深度 2（要求 ≥3）失败，没有产生 ready 或交付产物，不构成队列污染。20 次 claim 中有 2 次复用、18 次新导入，与来源面板 402→420（+18）一致。

## 失败条目（15 条，全部在 `export` 阶段）

| 阶段/原因 | 数量 | resource_id |
| --- | ---: | --- |
| 思维导图导出 CDP 超时（`MINDMAP_FAIL: cdp timeout Runtime.evaluate`） | 12 | `youtube-BigMGZhP34c`、`youtube-jl9JCmaF9Y0`、`youtube-RjsyaTCJAt8`、`youtube-uaQP0YY0Eso`、`youtube-vVwu4RDChsY`、`youtube-aIb-Lt7WX_s`、`youtube-jSM8v1rZ-Cg`、`youtube-7Q6MkcrpXYI`、`youtube-X3FPHVBOuks`、`youtube-bSRfeJDEjRs`、`youtube-0N2-6ZTl5bs`、`youtube-I2rmPPdrKfQ` |
| 思维导图「全部展开」后仍只有深度 2（要求 ≥3） | 1 | `youtube-lv3YqqWs0qU` |
| 演示文稿 viewer 备用下载 CDP 超时（`DECK_FAIL: cdp timeout Runtime.evaluate`） | 1 | `youtube-Sco0iou_q1E` |
| 信息图 viewer 未找到可导出的 lh3 图片（`IMAGE_FAIL: no lh3-hosted artifact image found in the viewer`） | 1 | `youtube-pUXS9snrZE4` |

全部由 producer 记录 `failed`，保留原因，未自动重试。多数条目已生成三张 Studio 卡片，但导出失败后不构成 ready。逐条 claimed_at/failed_at/原因见 `batch-report.json` 的 `resource_stage.failure_breakdown`。

## 独立核对

- **交付/合同/产物**：5/5 远端字节一致、5/5 合同字段完整、15/15 远端产物字节与上传记录一致。
- **来源**：4/5 通过，1/5 误复用（上节）。`ready-verification.json` 的 `all_ok=false` 是真实结果，已在报告和本记录中保留，不能当作全部通过。
- **内容**：抽读通过的 ready 摘要（如 `youtube-rSk8adHotDA`、`youtube-WS82R3o2dts` 仅用于判断来源）可见中文总结按问题、案例与迭代、取舍、玩家影响、可迁移方法和来源边界展开；`youtube-WS82R3o2dts` 的内容质量不作为可用结论。

## 视频阶段（可选私人学习，策略已开启）

- 读完 `references/pwe-learning-video.md`，`learning/plan.json` 的 `media_policy.video.enabled=true`；计划仅 1 条材料 `source:https://www.youtube.com/watch?v=2RPdqg5fiz8`（Venba），已有 ready 视频记录 `venba-video-20261110.json`。
- 基本批次结束后，以同一隔离画像和 headed Chrome 重开，只读探针通过：页面 `ready_state=complete`、ULTRA、无登录提示；Studio 面板 true、10 个新建控件、1393 张卡（187 张视频卡）、420 条来源；可见且可用的「视频概览」控件 1 个；deck 与 chat 可用。证据：`video-readiness.json`、`video-page-evidence.json`、`video-readiness-evidence.json`、`video-studio-probe.json`、`video-deck-probe.json`、`video-chat-probe.json`。
- 注册器 `learning-video.mjs next` 返回 `{"ok":true,"status":"no_candidate","candidate":null}`；`node automation/run-learning-video-batch.mjs --max 20` 退出 0，日志 `[no-candidate]` 与 `[done] {"ready":0,"failed":0,"stop_reason":"no_candidate"}`。按技能不改按入库顺序补选；未领取、未生成、未消耗视频额度，界面未显示配额提示（未出现需要读取配额阻断的场景）。

## 清理

- 写完本轮 `batch-report.json` 后执行 `python3 automation/prune-delivered-notebooklm.py --batch-dir <本轮 runs 目录> --apply`，一次成功（rc=0）。
- 核对 AI-Life-Mentor 与图床远端后清理 **99 份**已证明可从远端取回的本地副本：35 份 artifact（含暂存图床副本）与 64 份 OCR 幻灯片 PNG；合计 **401,248,256 allocated bytes**，`issues=[]`。回执 `retention-20261223T133350691410.json`。报告、ledger、失败的候选产物、浏览器资料与 JSON 审计记录保留；原共享脚本也会清理健康批次的 OCR PNG，本轮的 JSON 核对记录未删。
- 清理后再次运行独立审计（重新下载 15 个公开产物并核对上传记录、结构与 OCR），并写入最终 `ready-verification.json`。

## 待本人决定

1. **优先**：是否对 `youtube-WS82R3o2dts` 已交付的 `2026-1223-0854-design-fundamentals.json` 做消费端 quarantine；是否在修正来源隔离后重采。该项不能作为可用内容消费，本轮未改其 ledger 或已交付文件。
2. 本轮 15 条 failed 是否授权重跑（其中 12 条是导图导出 CDP 超时；另有 1 条导图层深不足、1 条演示文稿备用下载超时、1 条信息图 viewer 无 lh3 资产）。
3. 工作本现 1393 卡 / 420 来源，较昨日增加 60 卡 / 18 来源，且导图导出连续超时的比例上升；是否轮换或拆分工作本。是否授权为 `title_matches` 增加 video ID 等硬校验（共享管线改动，本轮未改）。
4. 上轮遗留 `youtube-7LU0h2mJEtc` 的隔离/重采仍待定。

## 证据

- 批次报告：`/Users/haodong/.local/state/learn-about-games/notebooklm-daily/runs/batch-20261223T0740-scheduled/batch-report.json`
- 同目录：`preflight.json`、`preflight-after-batch.json`、`browser-readiness.json`、`probe-*.json`、`page-evidence.json`、`batch-supervisor.log`、`launch*.log`
- 视频：`video-readiness.json`、`video-page-evidence.json`、`video-readiness-evidence.json`、`video-studio-probe.json`、`video-deck-probe.json`、`video-chat-probe.json`、`video-next.json`、`video.log`、`video.err`、`video-rc.json`
- 独立核对：`ready-verification.json`、`verify-ready-remote.out`、`verify-ready-remote.err`、`ocr-evidence/`、`notebook-sources-before-run.json`、`notebook-sources-after-run.json`
- 清理：`prune.out`、`prune.err`、`retention-20261223T133350691410.json`
