# 会话摘要：LAG 历史垃圾清理与方案 1 零新增费用云端托管实现

日期：2026-12-23 · 决策：無涘（「1 做 / 2 方案 1」） · 实现：Antigravity（`gemini-4-neon-xhigh`） · 跨模型风险复核：Codex（`gpt-6.3-astra` / `max`）

## 结论

1. **Task 1（本地历史清理 + 自动化止漏）已完成**：
   - 2026-12-21：运行 `prune-delivered-notebooklm.py --apply` 核对删除 1,145 个远端已有逐字节一致副本的历史媒体文件，释放 **9.97 GB**（回执：`~/.local/state/learn-about-games/notebooklm-daily/retention-20261221T204221553367.json`）。
   - 2026-12-23：删除未纳入 Git HEAD（`git ls-files tmp/` = 0）且 108 个大文件已逐字节核对在 `IMGStorage` 的 `Learn-About-Games/tmp/`（**1.2 GiB**）；清理已收口批次 `batch-20261221T0740-scheduled/ocr-evidence`（249M → 496K）和 `batch-20261222T0740-scheduled/ocr-evidence`（282M → 556K）的临时幻灯片抽帧 PNG 子目录，完整保留全部 `*.json` 核验记录。合计再释出 **~1.73 GiB**。
   - 更新 `automation/prune-delivered-notebooklm.py`：仅在无远端核验问题、批次以健康终态收口（`daily_limit_reached`/`no_candidate`/`completed`/`batch_limit_reached`）、且对应 `resource_id` 已交付远端并存在合法 JSON 核验文件时，自动清理 `ocr-evidence/youtube-*/slide-\d+\.png`；同时支持按交付记录绑定的多仓 GitHub blob + Google Drive MD5/size + `source_png_sha256` 核验后清理本地副本与转换前原始 PNG。

2. **Task 2（方案 1 零新增费用托管管线）代码与仓库已就绪，待本人一次 Google Drive OAuth 激活**：
   - 本机已安装官方开源 `rclone v1.76.1`（Homebrew）。
   - 已创建并核验首个公开 WebP 分卷图床仓 [`Medill-East/LAG-Images-01`](https://github.com/Medill-East/LAG-Images-01)（`PUBLIC`，默认分支 `main`），单卷上限默认 800 MiB，超限自动滚卷 `02`/`03`。
   - 新增 `automation/convert-webp.mjs`（`sharp` 信息图 q82、思维导图无损 WebP，校验 RIFF/WEBP 头及像素宽高一致）与 `automation/artifact_storage.py`（同一条目两张图片先全转完后按合计大小选定同一分卷仓，上传后回读 `/main/` SHA-256；PPTX 经 `rclone copyto --immutable` 上传 Google Drive `scope=drive.file` 公开文件夹，核对服务端 MD5/size、`rclone link` 文件 ID、匿名预览页及 HTML `<form>` 下载探测）。
   - 为避免打断当前仍在运行的 `batch-20261223T0740-scheduled`，默认在 `~/.local/state/learn-about-games/notebooklm-daily/storage-config.json` 缺省时维持旧 PicGo 路径，并在 `run-notebooklm-batch.sh` 启动时锁定当批 `LAG_STORAGE_MODE`。
   - 新增 `Learn-About-Games/src/lib/study-materials.ts` 与 `PWE-Harness/scripts/lag-library/{refresh.py,site_index.py,preview.html}` 对 `image_repo: "LAG-Images-NN"`（`.webp`）和 `slide_deck: "gdrive:<FILE_ID>"` 的向后兼容支持与严格白名单校验；保留存量 `IMGStorage` 记录不断链。
   - 新增一键激活脚本 `automation/setup-gdrive-storage.sh`（`rclone config create --no-output` 零回显、`chmod 600`、非空目录归属核验、`--drive-root-folder-id` 精准共享、真实 OOXML PPTX 探针上传验通后写入 `storage-config.json`）。

## 验收与跨模型复核

- **单测与构建**：
  - `Learn-About-Games` Python 单测：46/46 通过（含 `test_artifact_storage.py` 全部回归用例）。
  - `Learn-About-Games` `npm run build`：`astro check` 0 errors / 0 warnings，`vitest` 26/26 文件、270/270 用例通过，`astro build` 162 页通过。
  - `PWE-Harness/scripts/lag-library` 单测：15/15 通过。
  - `AI-Life-Mentor` NotebookLM 消费线单测：30/30 通过（无需改动）。
  - `LAG_STORAGE_MODE=invalid` 失败关闭实测退出码 2；`prune-delivered-notebooklm.py` 只读预览 `issues: []`。
- **独立跨模型风险复核（Codex `gpt-6.3-astra` / `max`）**：
  - 首轮 `01a2a116-df30-7f11-9747-a2bf1b762754`：指出 2 P0 + 5 P1 + 4 P2（含 `rclone config create --no-output`、原图哈希绑定、分卷同仓、Drive 匿名核验强化等），全部修复。
  - 二轮 `01a2a121-6fb7-7930-9e38-7cb102ae9b6a`：指出 5 项残余（含本机 `rclone v1.76.1 lsjson` 不存在时返回 `rc=3` + `[\n`、按交付记录绑定哈希、Drive pin 持久化顺序等），全部修复。
  - 三轮 `01a2a127-da79-74e2-b1f8-dd3dd43f240f` → 终轮 `01a2a12b-60a7-7b60-9dad-8c26e341043f`：收口最后 3 项边界修复，结论 **PASS (3/3)**。

## 实装与激活收口（2026-12-23 21:03 +0800）

- **解决 `rclone` 公共客户端 `403: rate_limit_exceeded`**：
  - 在本人现有 Google Cloud 项目 `YoutubeKnowledge`（`youtubeknowledge-506305`）开启免费 `drive.googleapis.com`。
  - 使用公开站点 `https://playwithexperiences.github.io/Learn-About-Games/` 与网域 `playwithexperiences.github.io` 补全品牌配置，将应用发布状态切换至 **正式版（In production）**，避免测试模式 7 天令牌过期。
  - 创建专属桌面应用 OAuth 客户端 `LAG-Slides-Rclone`，将凭证写入 `~/.config/rclone/rclone.conf`（`0600`），并立即删除 `~/Downloads/` 临时 JSON。
  - 升级 `setup-gdrive-storage.sh` 与 `artifact_storage.py`，支持直接导入桌面客户端 JSON、恢复中断授权与 `refresh_token` 校验（commit `2e9518b`）。
- **实测探针发现并修复线上误报**：
  - 首次真实 PPTX 探针上传并校验 MD5 成功后，发现 Google Drive 所有公开预览页源码内均含右上角登录按钮链接 `accounts.google.com/ServiceLogin`，触发原 `DENIED_MARKERS` 正文子串误报。
  - 修复 `artifact_storage.py`：保留 `final_url` 严格域名/路径跳转校验与权限拒绝短语校验，移除正文 `ServiceLogin`/`v3/signin` 子串误判，并补充回归单测（47/47 通过）。
- **最终上线验证（全部通过）**：
  - `setup-gdrive-storage.sh` 全流程实测通过：公开目录 `Learn-About-Games-Slides`（`id=1DNLdnz70uWw1NfbGH0GUKhfa8WhgzRhr`）、真实 PPTX 探针上传 + MD5 一致 + 匿名 `HTTP 200` 预览与 `zip-bytes` 下载通过 + 探针文件已自动清理。
  - 正式写入 `~/.local/state/learn-about-games/notebooklm-daily/storage-config.json`（`mode: "option1"`，`0600`）。
  - `prune-delivered-notebooklm.py` 在 `option1` 激活态下只读预览返回 `issues: []`。
  - 次日 07:40 起，新收集批次自动走「WebP 分卷 GitHub + Google Drive PPTX」零新增费用路径。
