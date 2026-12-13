# Changelog

## 2026-12-14 · 中文学习资料

- 在[资源表](https://playwithexperiences.github.io/Learn-About-Games/resources/?materials=1)筛选有中文学习资料的条目。可按主题、能力和关键词继续查找。
- 条目旁可查看中文导读、信息图、思维导图、幻灯片和可用的 PDF。导读取自原目录。图文附件由 NotebookLM 辅助生成，请以原视频为准。
- 有独立视频入口的演讲保留原页链接，补充资料不改变原片的语言和访问条件。

## 未发布 · 职业层级配色与图像依赖维护

- 职业地图的核心、重要、建议了解使用 PWE 共享极光青阶梯底色，保留文字及实线、虚线、点线的区分。
- Sharp 与对应 native 锁图更新至 0.35.5 补丁；其余依赖、职业映射和知识数据保持原样，其他依赖告警另行处理。

## 2026-11-10 · 公共界面采用 PWE 基线

- 全站共用界面接入 PWE 深浅配色、极光青链接与焦点、霞鹜文楷，并提高导航说明的小字号。
- 保留系统／浅色／深色偏好、页面内容、知识数据与 Logo；知识图分类色和职业层级填色仍待后续独立核对。
- 本地构建、深浅主题、窄屏与无脚本检查已通过；[改动与验证说明](docs/devlog/2026-11-10-pwe-ui-baseline.md)。

## 2026-10-14 项目职责收敛

- 研究目录移至 Game Program Atlas，保留搜索、筛选与学位关联功能。本站导航和首页直接链接 GPA；旧研究生态地址保留迁移说明，不再加载组织数据。
- 游戏变迁、设计知识和资源内容保留在 Learn About Games。

## 2026-10-13 博士申请经验资源

- 收录 egggrass《欧洲游戏研究博士申请经验分享》，归入职业与行业实践，导读连接研究社群与跨学科定位；保留署名、个案经验边界和原文链接，不转载正文，不把文中招生预测作为已核事实。

## 2026-09-13 Innovation Atlas 全量主张复核

- 逐项复核195对象、160关系和172原证据，补26项材料，现为198来源；修复版本、证据范围和原文入口。
- 补正开发者确认的影响与系列发展，保留Dominion作者反例；19条编辑比较撤去因果箭头。
- 比较统一标为“机制比较”；阅读路线覆盖与因果证明分开验收。详见[核查说明](docs/devlog/2026-09-13-atlas-full-verification.md)。

## 2026-09-12 空间、输入与近期版本

- 再增49历史对象（含6机制观察与3桌面游戏）、40关系和45来源，目录195/160/172；补足三维格斗、平台、赛车、体感、移动与中文作品，并加入2025–2026版本实例。
- 七个比较入口保持同一catalog；修复初始深链接在手机上落到年代目录、选中地图节点不在视野的问题。
- [公开设计说明](docs/devlog/2026-09-12-how-gameplay-changes.md)；具体来源与失败记录见第三、第四批研究回执。

## 2026-09-12 模组与音乐发展路线

- 新增12作品/版本、14关系、14来源，总量146/120/127；补入BuildCraft、DDR、Guitar Hero、Warcraft III/DotA和早期射击模组。
- 新增模组、音乐表演两个比较入口；保留创作/公开版本和结构相似/直接影响边界。研究记录见 [第二批补全](docs/research/2026-09-12-atlas-mods-performance.md)。

Learn About Games 的上线行为记录在这里。未来计划请看 [ROADMAP.md](ROADMAP.md)。

## 2026-09-12 · 第一批证据扩充

- 新增32个游戏/版本对象、6个机制观察与20条关系；目录达到134对象 / 106关系 / 113来源。补入RPG、模拟、在线世界、卡牌、格斗、竞速、音乐及中文作品，并覆盖到2024年。
- 新总览扩为13个阅读区域；精确时间轴从数据推导末端刻度，避免2020年后对象落出画布。来源语种支持简体与繁体中文。
- 明确早期体验、资料片和重制版的日期语境；保留UO与Minecraft的无向结构比较，不添加未证实的Slay the Spire → Balatro或Minecraft原版 → Factorio直接影响边。

## 2026-09-12 · 创新历史总览

- 修复精确年份网络中文献跳转与位置恢复受全局平滑滚动干扰的问题，返回时保留原地图位置和键盘焦点。

- `/atlas/` 重做为年代 × 九条阅读脉络的总览。作品与机制共处一图，新增三个比较阅读入口、搜索、相邻关系与浮动证据面板；保留全图位置、浏览器返回和无脚本年代目录。
- 原精确年份网络移至 `/atlas/network/`，仍使用同一个 catalog。修复内容扩展后场景高度未覆盖作品下边界的问题。
- 依据两家博物馆年表补入 12 个历史对象，合计 96 对象 / 86 关系 / 78 Evidence；没有为新增锚点编造影响边。页面公开地区、品类与近年覆盖缺口。

## 2026-09-10 · 依赖安全修复

- 已由 [run 34453141646](https://github.com/PlayWithExperiences/Learn-About-Games/actions/runs/34453141646) 部署 `7a101aa`；12 条 GitHub 依赖告警均为 fixed，开放告警为 0。云端 206 单元测试及 141 Chromium 用例通过（4 项条件跳过）；线上访问与筛选复核正常。

- 升级 Astro 7.2.0 → 7.2.8、Vitest 4.1.10 → 4.1.11，并将 sharp、SVGO、js-yaml、fast-uri 及关联依赖更新到修复版本。没有忽略、降级或手动关闭安全告警。
- 安装后的完整 `npm audit` 为 0 个已知漏洞；正常 AVIF 解码、类型检查、206 项单元测试与 152 页静态构建通过。网站内容、EGDS 定义、资源数量与公开访问方式保持不变。

## 2026-09-10 · EGDS v0.3 同步

- 仓库恢复 Public，GitHub Pages 已重新上线。Runtime `66a5e8c` 由 [run 34445710700](https://github.com/PlayWithExperiences/Learn-About-Games/actions/runs/34445710700) 成功部署；云端 206 单元测试、141 Chromium 用例通过（4 项条件跳过），构建 152 页。线上四条关键路由、EGDS 四层与资源筛选已核对。

- 方法介绍、首页、About、能力地图与手感路径对照采用“体验型游戏设计系统 / Experiential Game Design System”。认知过程改为感知、理解、归因、重构；内容结构改为体验形态、主观感受、感受诱因、设计杠杆。
- 体验形态包含曲线、段落、循环、瞬间四种尺度，不再单列旧版情绪体验层。补充分析／设计双向用途、三类杠杆与本站能力地图扩展的边界。
- 与 EGDS 项目确认当前定义；旧文章题名和稳定深链保持历史兼容。EGDS 方法论版本不等同于本站软件版本。

## 2026-08 · 私有完善阶段记录

以下按当时工作段保留，包含当时的术语与未发布状态；当前 EGDS v0.3 定义及公开分享方向见上方最新条目。

- 内容目标审计已落地：当前 catalog 为 44 个 Source、5437 个 Work Item、5590 个 Access Version，规范化 canonical URL 5437/5437 唯一；新增只读 `scripts/audit-content-targets.mjs` 与 `auditAtlasRoutes()`，以事件、演进、承载作品和 Evidence 闭包确认 FPS、RPG、开放世界四条路线完整。无证据闭合的透镜继续保留为空或未闭合状态，不用时间相邻关系补边。
- 完整收录三个官方 YouTube 频道的公开视频：GDC Festival of Gaming dump 1914 条、Game Maker's Toolkit 237 条、Masahiro Sakurai on Creating Games 英文频道 300 条；按 YouTube video id 去重后新增 2310 个 Work Item、2310 个免费英文 Access Version 和 2 个 Source。目录达到 43 个 Source、5430 个 Work Item、5583 个 Access Version。新条目不写 `whyRelevant`，因此与 `summary` 相同的比例为 0/2310（0%）；标题不足以支持细分类的 1181 条只使用 `design-fundamentals` 保守兜底。研究记录另列出仅提议频道与字幕取料边界。
- Innovation Atlas 地图模式改为三个互斥的主视角：代表作品、品类发展、创新事件。作品视角只呈现游戏／硬件／实验程序主节点，品类发展只呈现品类与创新事件节点，创新事件视角只呈现事件节点；其他实体仍在详情、承载作品和索引中可达。三种视角共享同一全局节点与关系数据，Genre Family 只负责高亮，不制造孤立子图；当前基线为 84 个节点、86 条关系、25 个创新事件、20 条演进关系与 76 项 Evidence。
- 完成一次全局数据与运行态审计：3120 个 Work Item、41 个 Source、3134 个 Access Version、42 个 Capability、12 个 Knowledge Topic 与 69/55/76 的 Innovation Atlas 节点／关系／Evidence 均通过引用闭包、规范化 URL ownership、主题约束与页面回归；新增 `RESOURCE_ACCESS_VERSION_DUPLICATE` 构建期诊断，拒绝同一 Work Item 内完全重复的访问版本身份。审计同时明确：`capabilityIds` / `knowledgeTopicIds` 是可回溯的入库元数据，不声称已逐篇阅读全文；批量映射风险进入后续人工抽查队列，详见 [全局审计 Devlog](docs/devlog/2026-08-16-global-audit.md)。
- 手感与反馈路径的关注面现在保留多标签，但每个标签都必须能回溯到该 Work Item 自己的 `capabilityIds` 或 `knowledgeTopicIds`；移除“没有命中就归入跨支柱”的不可审计回退，并将“玩家视角转换”从叙事证据改为研究与验证证据。首轮 100 条精选资料已完成运行时审计：无未分类项、无玩家视角误标叙事项；这是一轮映射校验，不代表 3120 条目录都已完成逐条人工语义复核。
- 学习路径新增可重叠关注面：玩法与挑战、叙事与表达、美学与表现、技术与实现、研究与验证、跨支柱。每条资料可同时属于多个关注面，六阶段主线、EGDS 对应关系与 100 条精选资料保持不变；无 JavaScript 时完整资料仍可读。
- 新增首条可复用的学习路径试验 `/resources/paths/game-feel/`：从真实资源目录中按“感受、理解、解构、重构、整合、练习”六阶段精选 100 条手感与反馈资料；前四阶段分别明确对应 EGDS 的情绪体验、主观感受、客观原因与设计杠杆，并为每阶段提供练习、产出和退出条件。路径是可回到资源库的策展建议，不计算分数、证书或完成率。
- 地图模式在选中品类后提供两种可逆视角：代表作品视角保留完整 69 节点／55 关系网络，品类发展视角同样保留全图，只把匹配的 Innovation Event 与演进关系提高强调；游戏、硬件与实验程序不会被误当作消失的数据。
- Innovation Atlas 现在把“创新事件路线 → 承载作品”作为品类发展视角的阅读顺序：事件节点覆盖第一人称射击视角、垂直空间战斗、网络化战斗空间、角色成长、开放世界非线性探索、锁定目标战斗与程序生成单局结构；点击事件仍可进入 Doom、Quake、Half-Life 等承载证据。选择 Genre Family 后只改变强调和路线语义，不把任一品类隔离成独立网络；无证据的品类继续显示明确空状态。
- 品类发展视角现在把 Innovation Event 放在地图的中央主带：事件按时间形成可读的演进层，承载作品与硬件／实验程序下移为证据层；代表作品视角仍保留原有作品优先的同一张全图，两个视角不复制、不删除实体。
- Innovation Atlas 进一步把事件节点放回地图主叙事：移除地图前的 7 张平铺事件卡，保留默认收起的紧凑索引；事件节点使用强调边框与更高层级，事件演进关系使用连续强调线，承载作品保持次级虚线样式。
- 资源目录当前已有 3120 个 Work Item；此前已完成的英文优先 GDC Vault 会话、中文与少量日文条目继续保留。本轮新增 1000 条 Game Developer 官方文章，没有重复导入 URL；后续扩展仍以逐页核验、规范化去重和主题/能力错配审计为门槛。
- 资源表事实筛选改为常驻紧凑工具栏：七项筛选、搜索、结果数和展开／收起在同一表头直接可见，不再额外包一层“按事实筛选”标签；访问版本详情提高层级并使用明确不透明背景，避免透出相邻 Work Item。
- 通过全站短文案换行检查，首页、EGDS、Career、Atlas 与资源页的说明文本使用 pretty 换行与中文严格断行，减少被截断的孤字与只有一两个字的第二行；EGDS 长标题和框架节点标签也不再被窄列强制截断。
- 新增 1000 条经 Game Developer 官方页面 HTTP 200 与页面 metadata 核验的英文 Work Item；目录达到 41 个 Source、3120 个 Work Item 与 3134 个 Access Version。此前 GDC 会话继续统一保守标记为 subscription，不把搜索摘要或录播可用性推断为事实。
- 减少 Career、EGDS 与资源页重复装饰分割线，保留表格行和必要结构边界；资源表标题、搜索、事实筛选、结果数与展开操作继续共用紧凑表头。
- Innovation Atlas 新增“解谜冒险结构谱系”证据透镜，复用已核查的解析器到图形冒险结构关系，并将其同时作为 Puzzle 与 Adventure Family 的非排他研究入口；全局网络节点、关系与位置保持不变。
- 修正资源主题映射：GDC 的 `Your Game Career – What You Need to Get Hired` 及 7 条同类求职、教育转行业与工作环境会话改归新增“职业与行业实践”，不再错误落入“手感与反馈”；该主题以官方 GDC 的 Game Career Seminar / Game Career Education 标注为依据。
- 资源表把搜索、事实筛选、结果总数和展开／收起合并进同一工具栏；事实筛选在增强态默认收起、带 URL 筛选时自动展开，无 JavaScript 仍保留完整禁用控件与说明。访问版本详情改用不透明的层级表面，避免浮层透出底下条目。
- 成长资源目录新增搜索框（支持标题、简介与来源的中英文检索、NFKC 归一化与可分享 `q` URL 参数），并将 Work Item 改为更窄的编辑型行；桌面展开态中位行高约 94px，移动端继续保持单列可读。
- 进一步收紧 Work Item 行：访问版本入口回到同一行末端，展开详情改为不打断目录节奏的下方详情区；桌面行不再为“查看访问版本”单独占一行，移动端仍保持原生顺序展开。
- 按“英文与中文优先、日文低优先级”的方向新增 500 个经 GDC Vault 官方 sitemap 与会话页逐条核验的英文 Work Item；目录达到 41 个 Source、1110 个 Work Item 与 1124 个 Access Version。GDC Vault 会话统一保守标记为 subscription，不把搜索摘要或完整录播可用性当作事实。
- 成长资源扩充完成首个 300+ 目标批次：净增 385 个经过官方页面或可复核原页核验的 Work Item，目录达到 41 个 Source、610 个 Work Item 与 624 个 Access Version。新增以英文 GDC Vault／Game Developer、学术章节、课程与方法指南为主，另补 18 条中文 Work Item 与 8 条日文研究；所有条目规范化 URL 去重、恰属一个资源主题并保留检查日期，不添加评分或排名。
- 将 `PlayWithExperiences/Learn-About-Games` 暂时从 Public 改为 Private；未经身份验证的仓库 URL 与原 GitHub Pages URL 均返回 404，并手动停用 Pages workflow，避免私有完善期间触发无效部署。历史发布证据继续保留，重新公开前需完成当前核心体验修正、重新启用 workflow 与线上验收。
- EGDS 取代通用分组成为能力地图的唯一知识骨架：28 个方法节点表达体验设计、从计划到落地、团队、产品／盈利与更广语境；体验设计内部固定显示体验旅程以及感受 → 理解 → 解构 → 重构，并由重构进入叙事、美学与表现、玩法与挑战三类设计杠杆。
- 新增独立 `/egds/` 方法介绍页，并从 About 与能力地图提供上下文入口。页面以 Digital Garden 当前工作模型为先，公开情绪曲线作为整体入口，以及感受 ↔ 情绪体验、理解 ↔ 主观感受、解构 ↔ 客观原因、重构 ↔ 设计杠杆四组对应关系；四篇已发布文章保留历史位置，顶层导航继续保持四项。
- 42 个 Capability 与 12 个 Knowledge Topic 只在一个叶容器中按需展开；64 条 `supports` / `complements` 关系默认不显示，只在选中 Capability 时显示其直接关系。桌面取消纵向嵌套滚动，1024px、320px 与无 JavaScript 使用同源原生层级和关系大纲。
- `AAA · Game Designer`、`AAA · Creative Director` 与 `Indie · Solo Developer` 通过地图公开事件叠加到 EGDS；Career priority、个人实践状态、展开／关系选择各自独立，不生成职业适配、差距、完成率或总分。无 JavaScript 时三份画像摘要、依据、详情与资源链接仍可访问。
- 删除旧 Domains / mapGroups JSON、placement 字段、catalog 类型、validator、generic geometry helper、无消费者样式与公开方法论残留；EGDS Framework Node、Capability、Knowledge Topic 成为当前三类地图实体。
- 最终全局复审修复响应式 EGDS 大纲的三个盲区：JavaScript 增强态只保留一个展开叶，1024px 深层实体恢复单列横向可读，折叠叶直接显示 Career 三档事实计数；无 JavaScript 仍保留原生多开能力。
- 将三个 Career Lens 合并为能力地图内的职业标签，顶层导航从五项收敛为能力地图、成长资源、创新变迁、关于本项目四项；`/careers/` 保留静态兼容跳转。选中画像的映射、依据、限制、复核日期和来源紧邻标签控件显示，应用、切换和聚焦不再推移地图。
- 深色 Career Lens 以不透明填充、2px 边框、实线／虚线／点线和中文标签共同表达核心／重要／建议了解；未收录节点仍完整可读，不隐藏、不评分。
- 成长资源改为 15 个默认收起、可独立展开的主题子表，并提供展开全表／全部收起；七维筛选会自动打开有匹配结果的组。38 个 Source 进入独立目录，225 个 Work Item、239 个 Access Version 与 12 条外部观察保持完整；构建期强制每个 Work Item 恰属一个主要资源主题。最新批次新增 7 条 GDC Vault 原始会话与 9 篇 Game Developer 作者文章；不添加站内评分、排名或审核等级。
- EGDS 桌面地图改用一套共享四列网格；过程阶段和三个四节点主行共用列中心，结构线公开并命中明确的方位端口。Career 未选时不再保留空白依据区，选中后使用整宽、自然高度内容，不再放进固定高度内滚动盒。
- EGDS 桌面地图增加由现有父子几何派生的五条中性分支领地与体验过程子带；根主干、分支线、子级线、过程箭头和背景网格使用不同且可测试的视觉权重。数据仍是同一组 28／42／12／64，领地不是新分类或评分。
- EGDS 的所有父子包含关系统一为从左向右展开；总览与聚焦态共享同一方向语法，Career 聚焦时五条主分支的同源事实计数仍可见。结构线不再用上下方向混合表达所有权。
- Innovation Atlas 增加显式地图模式：模式内普通滚轮按连续 delta 围绕指针缩放，wheel 与 drag 写入按帧合并；当前地图模式使用固定全视口工作区并锁定背景滚动，Esc／退出会恢复页面、画布与焦点。早期史新增 9 节点、5 条有证据关系和 9 项 Evidence，总量为 36／30／49，并补充 1958、1960、1970 时间刻度与所有范围节点的日期校验。
- Innovation Atlas 的唯一证据透镜控件现在属于同一个全屏工作区；切换 Roguelike／Metroidvania 只改变强调，不退出地图模式，也不重置缩放、平移、搜索或节点几何。
- Innovation Atlas 新增 10 个非排他 Genre Family 浏览入口，并把谱系扩为早期电子游戏、Roguelike、Metroidvania、平台与跳跃、解析器冒险到图形冒险、第一人称射击、即时战略 7 条证据透镜。Atlas 现有 58 节点、42 条关系和 69 项 Evidence；Family 不生成关系，透镜切换不隐藏、不重排或移动全局网络。
- Atlas 新增 Maze War、Catacomb 3-D、Wolfenstein 3D、Doom、Quake、Half-Life、Dune II、Warcraft、Warcraft II 与 StarCraft；只连接开发者、机构馆藏或同期材料能够支持的 6 条关系，不用年代接近补推断边。“适应全图”现在可在必要时低于 50% 手动缩放下限，避免高画布底部被裁切。
- Atlas 最终质量审查补上客户端幂等启动、扩展 Evidence provenance 原子校验和关系端点线段边界合同；同一模块重复执行不再产生第二套 listener／state owner，新研究证据不能留下半套来源元数据。
- Atlas 的 Family 面板不再把不可操作的谱系名称伪装成链接：同一 Theme 在不同 Family 中都是可直接选择的真实按钮，空 Family 明确显示“0 条已核查谱系，待研究”；全屏地图改用紧凑谱系条，不再让浮动目录遮挡工具和画布。
- EGDS 展开不再重排或隐藏总览骨架；28 个方法节点、五条分支领地、结构线和过程线在展开前后保持原位，具体 Capability／Knowledge Topic 进入独立下方带。同一数量按钮可再次收起，Escape 也可撤销当前展开或选择。
- 资源 stop-condition 批次只纳入 5 项可逐页核验资料，使目录达到 38 个 Source、179 个 Work Item 与 193 个 Access Version；因 Exa 免费额度返回 429、中文非演讲原页证据不足，没有用平台搜索页或证书失败页面凑满原定数量。URL 归一化、跨 Work ownership 和研究 notebook 对账都增加构建期保护。
- 较早的私有完善 runtime 已推送到远端 `codex/v02`；当前本地候选包含地图／Career、Atlas 与资源扩充的未推送提交。本轮尚未推送或部署，Pages workflow 仍保持手动停用。

## [v0.2] - 2026-08-09

### Deployed

- GitHub Pages workflow [run 31282275108](https://github.com/PlayWithExperiences/Learn-About-Games/actions/runs/31282275108) 成功发布 runtime commit `0b6bfb462f7b697ac526a9c6bf48a95878ed642a`；build、Chromium E2E、artifact 与 deploy 全部成功。
- 线上复核确认 8 条关键路由均为 HTTP 200；地图 54 个节点／64 条关系、3 个 Career Lenses、20 个 Source／128 个 Work Item、Atlas 27 个节点／25 条关系／40 项 Evidence 与 320px 无横向溢出合同均成立。
- 较早的 [run 31282121063](https://github.com/PlayWithExperiences/Learn-About-Games/actions/runs/31282121063) 因 Ubuntu 浏览器产生 3px 垂直滚动取整差异而在单条 E2E 断言失败，没有上传 artifact 或部署；测试改为保留横向位置精确合同，并允许不超过 4px 的纵向取整差异。

### Added and changed

- 新增 `AAA · Game Designer`、`AAA · Creative Director` 与 `Indie · Solo Developer` 三个带生产语境、依据和复核日期的 Career Lenses；它们复用同一张能力地图，只改变强调，不生成评分、缺口、完成率或统一建议步骤。
- Innovation Atlas 从 Roguelike 种子列表重构为一张可横向浏览的全局时间网络，包含 27 个节点、25 条有证据关系和 40 项文献；Roguelike 与 Metroidvania 透镜只改变强调，不隐藏、不重排、不移动实体。
- Atlas 的 Game、Innovation 与 Category Formation 使用不同形状；有向关系在目标节点边界显示箭头，无向关系双端对称。320px 使用按年代组织的关系等价大纲，并保留节点、关系与原始题名／语种证据详情。
- Atlas 节点与关系在 JavaScript 可用时打开原生选中详情，关闭后恢复网络焦点、页面位置和横向位置；无 JavaScript 时继续使用原生详情。40 项 Evidence 集中为唯一文献索引，实体详情只保留可返回网络的引用。
- 修复 Atlas 主题切换后非匹配箭头、无向端点与移动关系引用仍保持高亮的问题；非匹配关系现在使用满足对比要求的中性色和非颜色线型反馈。修复 320px 无 JavaScript 页头中品牌、外观控件与说明发生碰撞的问题。
- 新增 `Devlog 003`，记录 v0.2 为什么从卡片、单一画像、两条资源与独立时间线转向知识网络、事实资源目录和证据透镜。
- 能力与知识议题详情现在直接按运行时 catalog 顺序显示关联 Work Item，并提供 `capability`、`knowledgeTopic`、`resourceTopic` 稳定筛选深链；没有直接资源的能力诚实显示空状态与贡献入口，不经过 Trail 或规定学习顺序。
- 成长资源现在把 20 个 Source 与 128 个 Work Item 作为两类独立、可发现的实体：主资源页服务端输出完整目录，20 个 Source 均有静态详情页，15 个无顺序资源主题继续保留独立入口。
- 新增资源主题、知识主题、能力、可消费语言、媒介、访问方式与 Source 七维事实筛选；筛选状态写入稳定 URL 参数并支持 reload、history back 与 pageshow，无 JavaScript 时仍可阅读全部目录。
- Work Item 改为紧凑编辑列表，逐项展示来源、媒介、原始语言、访问版本、关联说明、地区限制与带日期的外部公开观察；外部观察不参与站内评分、排名或排序。
- 修正能力地图的开放网络表达：领域改用不封闭的局部边界与极淡底场，提高支持/互补关系的默认可见度，并把 320px 节点摘要移入原生 disclosure，保留所有直接详情链接与无 JavaScript 可达性。
- 能力地图从两列卡片替换为同一 catalog 的两种等价呈现：桌面使用 8 个开放知识地域、42 个能力节点、12 个知识议题节点与 64 条可解释关系，320px 使用可直接进入节点并展开文字关系的大纲。
- 新增 12 个知识议题静态详情页，并让全部能力详情显示领域、支持/受到支持/互补关系、相关资源与独立的浏览器个人实践记录；地图页不再内嵌旧职业下拉控件。
- 新增跟随系统、浅色、深色三态外观：显式选择在当前浏览器保存，并在样式绘制前恢复；无 JavaScript 时继续跟随系统且控件明确不可操作。
- 一级导航收敛为能力地图、职业方向、成长资源、创新变迁与关于本项目五项用户任务；项目治理资料不再与学习动作同级。
- 新增 About 项目资料入口，集中链接 Roadmap、Changelog、Devlog、Methodology、Contributing 与 README，同时保留既有公开 URL。
- 新增 `AAA · Game Designer` 职业方向入口，公开其参考边界、依据链接和复核日期，并链接回同一张能力地图而不复制角色知识树。
- 首页三个入口现在分别进入能力地图、职业方向和成长资源；320px 使用可键盘操作、无 JavaScript 仍可达的原生紧凑导航。

## [M0] - 2026-08-08

### Deployed

- GitHub Pages workflow [run 31266716396](https://github.com/PlayWithExperiences/Learn-About-Games/actions/runs/31266716396) 成功发布 final-review commit `8697a6b5fa56a7f6a5e15276b86ed36060cb32a2`；线上首页已复核当时的 `AAA · Game Designer` 当前态说明。
- GitHub Pages workflow [run 31265746032](https://github.com/PlayWithExperiences/Learn-About-Games/actions/runs/31265746032) 成功发布 Task 7 acceptance bundle commit `d079d83c14d2823c597d9c831c907f61fd6e62c8`，站点位于 [https://playwithexperiences.github.io/Learn-About-Games/](https://playwithexperiences.github.io/Learn-About-Games/)。
- 线上复核确认：首页包含已发布 Playtest 文案，Resources HTML 包含 disabled no-JS select 与说明，Devlog 索引包含 `Devlog 002`。
- 较早的 [run 31264625728](https://github.com/PlayWithExperiences/Learn-About-Games/actions/runs/31264625728) 是首次基础部署历史，不包含后续 Task 7 验收修复。
- 公开页面保留 `/Learn-About-Games/` 项目子路径。

### Added

- 发布 9 个领域与 9 个能力入口的能力地图骨架；Playtest 作为当时唯一完整纵向切片进入具体内容。
- 发布 Playtest 能力页、基础主题页、两条具体 Work Item，以及按可消费 access version 工作的中文与英文筛选。
- 发布 `AAA · Game Designer` 参考画像与浏览器本地个人学习状态；两者独立表达，不计算职业或个人分数。
- 发布站内 Game Innovation Atlas 八类框架与 Roguelike 证据种子，包含 8 个 Game、1 个 Innovation、7 条已证实关系和 9 项来源。
- 发布 Roadmap、Changelog、Devlog、Methodology、Contributing 与跨 AI 连续性记录。

### Fixed

- 修复首页把已发布的单一 `AAA · Game Designer` 参考画像写成未来功能；文案现明确它只用于理解一种生产语境、不作评分，更多画像后续扩展。
- 修复未应用或已清除画像时仍可见的职业标签，并让依赖脚本的职业、个人进度与语言筛选控件在无 JavaScript 时保持可信的禁用状态与说明。
- 修复浏览器 history 与 bfcache 返回后职业透镜或资源语言筛选未重放派生状态的问题。
- 修复移动端共享导航溢出、Atlas 关系方向不明确、箭头误继承节点样式，以及 Devlog 索引重复显示同一标题的问题。
- 为 Pages build job 增加 `pages: read` 最小读取权限，同时保留 deploy job 独有的写入与 OIDC 权限。
