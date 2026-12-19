# PodWiki AI 维护指南

本文件适用于整个仓库；子目录存在更具体的 `AGENTS.md` 时，同时遵守其规则。

## 扫描剧集更新

扫描节目、频道或 feed 是否有新剧集时，依次完整阅读：

1. [内容标准](./docs/content-standard.md)：播客与完整单集的收录边界；
2. 对应节目 `shows/<show-id>/README.md`：已核实来源与节目级例外；
3. [PodWiki 扫描剧集 skill](./.agents/skills/podwiki-scan-episodes/SKILL.md)：扫描范围、
   完整性、去重、结果状态和候选清单契约。

扫描只生成被 Git 忽略的证据和候选清单，不下载媒体、不创建单集目录、不运行 ASR、
不更新索引。必需来源无法完整覆盖时只能报告 `partial` 或 `blocked`，不得报告
“没有更新”。

## 新增或处理单集

开始修改前，依次完整阅读：

1. [单集处理流程](./docs/episode-processing.md)：端到端步骤、输入输出和停止点；
2. [内容标准](./docs/content-standard.md)：目录、元数据、状态、逐字稿、译稿与索引契约；
3. [PodWiki 添加剧集 skill](./.agents/skills/podwiki-add-episodes/SKILL.md)：精确输入、
   来源限制、ASR 恢复语义和完成检查。

按流程选择相关模板和脚本，不要从已有单集反向猜测未核实的元数据。

## 本地大模型与共享资源

- 英文逐字稿的中文翻译交给 Codex 的 Luna 子代理（`gpt-6-luna`）。主代理固定英文源稿，分派连续段落，组装译稿并核对段号、时间戳、术语和哈希。按[单集处理流程第 8 节](./docs/episode-processing.md#8-英文正式稿生成逐行中文译稿)记录生成来源及审核状态。
- 总结、全文阅读笔记等文本大模型任务优先使用 LM Studio 中已安装且适合任务的模型，通过其本地 API 调用。先核对模型标识、量化格式、上下文容量和服务可用性，避免在项目中重复下载权重。
- 首次用于正式批量处理前，用少量代表性片段核对漏译、术语、逐段对应和耗时；不凭版本号或推理引擎名称宣称质量更好、速度更快。执行记录中保存实际模型、提示词、参数和输入来源，保留原有 machine／draft 审核状态。
- LM Studio 不支持或不适合的专用模型，先检查用户 Models 目录中的可用副本，再按需下载到共享位置。此机器的共享位置为 `/Users/eric/Models`，PodWiki 模型存放在 `/Users/eric/Models/PodWiki`，项目 `.cache/models` 通过软链接引用；可提交代码中的路径应支持配置，不写死个人绝对路径。
- 新 checkout 下载模型前先运行 `uv run --no-sync python scripts/setup_shared_models.py`，
  创建用户级共享目录的链接；可用 `--shared-root` 覆盖位置。迁移前确认没有活动模型任务，
  两处都存在模型时先核对冲突，禁止覆盖。
- ASR 和时间戳对齐继续使用对应的专用模型；文本大模型不替代转写或对齐，不因 LM Studio 不可用而静默改用远端服务。
- uv 默认使用用户级共享依赖缓存，可用 `uv cache dir` 核对。不要重新设置项目本地 `.cache/uv`，除非操作者为明确的隔离需求显式覆盖。

## 不可省略的规则

- PodWiki 只收录播客。账号或频道身份、视频时长、访谈外观、标题中的 `EP` 都不能
  单独证明内容是播客；新节目必须有发布者的播客声明、公开播客 feed/平台页，或
  明确标为播客正片的官方合集。只导入完整单集；片段、预告、Shorts、普通视频、
  课程、演讲、发布会、直播及回放默认排除，除非发布者也把同一完整内容作为
  该播客的正式单集发布。
- 只保存去除追踪参数的规范来源 URL；正式期号必须来自发布者，不按输入顺序推断。
- 可以在用户明确授权的平台、登录身份与来源范围内，使用现有浏览器会话或 cookies
  下载用户有权访问、且原本符合本仓库收录边界的公开免费完整单集。登录态只作为
  访问与传输上下文，不扩大节目、批次或内容授权；不得绕过会员、付费、私密、地区
  或其他访问控制。cookie、token、浏览器配置和其他凭据只允许临时存在于被 Git
  忽略的 `.cache/`，不得写入命令输出、日志、sidecar、Markdown 或 Git。
- Bilibili 登录态出现中文 AI 字幕时，优先按添加剧集 skill 保存原始字幕响应并使用
  `scripts/import_bilibili_subtitles.py`；不得记录带 `auth_key` 的签名 URL，也不得忽略
  已发现字幕改跑音频 ASR。
- 保留已有来源和 ASR 产物；只有明确要求覆盖时才使用重转写或重对齐选项。
- 下载媒体、日志和临时文件只放在 `.cache/`；模型权重按上面的共享资源规则存放，
  项目仅保留被忽略的引用。上述本地资源不得提交到 Git。
- 正式本地 Qwen ASR 按平台选择 Apple Silicon/MLX 或 Windows/NVIDIA CUDA；不得因
  平台不同而静默切换到远端服务。
- 本地长 ASR 逐集、逐子进程串行执行，避免并发争用 Metal 统一内存或 CUDA 显存，
  并以子进程退出作为对应加速器资源的回收边界。
- 英文正式逐字稿必须同时提供逐段对齐的中文译稿，并保持英文稿为 selected 原文。
- YouTube 官方完整正片播放列表可以作为发现面；tracked 视频必须保留大小写敏感的
  `video_id`、官方 `channel_id` 和扫描时的 `playlist_id`。存在发布者英文 `json3`
  字幕时优先使用字幕导入器，保留发布者原始字幕并配对逐段中译稿，且 `asr/youtube-subtitles/`
  产物链受 `scripts/validate.py` 的严格 JSON、来源 ID 与 SHA-256 校验约束。重导既有平台
  `zh-Hans-en` 机器译轨时，逐事件时间轴必须完全一致。
- 发布者材料概览使用 `summary: outline`，完整机器稿生成的总结使用
  `summary: draft`，机器逐字稿和机器译稿使用 `machine`；没有完成对应人工工作，
  任何内容都不得标记为 `reviewed`。

## 完成门禁

提交前至少完成以下检查，并分别报告每集达到的状态和剩余人工审核项：

```bash
uv run --no-sync ruff check scripts tests .agents/skills/podwiki-scan-episodes/scripts
uv run --no-sync mypy scripts .agents/skills/podwiki-scan-episodes/scripts
uv run --no-sync python -m unittest discover -s tests -v
uv run --no-sync python scripts/validate.py
uv run --no-sync python scripts/audit_correction_migration.py
npm --prefix apps/web run check
git diff --check
git status --short
```

同时确认根 README 与对应节目 README 的索引已同步，媒体仍被忽略，预期的 ASR 与 Markdown 产物可被 Git 跟踪。

## PR 与 Vercel 发布规则

- **普通 PR / 合并 `main` 不自动触发 Vercel 构建**：`apps/web/vercel.json` 已设置 `git.deploymentEnabled: false`，且 Vercel 项目已关闭 Preview 自动部署；`main` 分支也不再将 `Vercel` 作为必需检查项。如果用户只要求提交或合并 PR，只需提交代码、通过精简后的 GitHub 检查并合并即可，**不要**主动触发 Vercel 部署。
- **仅在用户明确说“发布”时发布 Vercel**：当用户明确要求“发布”时，再由 agent 将目标提交合并进 `main` 并主动触发 PodWiki 正式环境（`podwiki.vercel.app`）部署，完成线上核验后再执行下方部署清理规则。
- **精简后的 CI 门禁**：`.github/workflows/quality.yml` 按变更路径执行——`Python, supply chain, and content` 每次运行（纯内容/文档 PR 仅跑空白检查、`validate.py` 与 `audit_correction_migration.py`），涉及 `scripts/`/`tests/` 时运行完整 Python 校验与测试，涉及 `apps/web/` 时运行 `Web`，涉及 `pyproject.toml`/`uv.lock`/CUDA ASR 时运行平台安装检查。

## Vercel 发布后的部署清理

- 每次获授权发布 PodWiki 时，发布收尾必须包含旧部署清理；仅作用于 PodWiki，其他项目不在此规则范围内。
- 必须先确认本次正式部署为 `READY`、提交 SHA 与本次发布一致，且 `podwiki.vercel.app` 已指向该部署；完成线上功能核验后才能删除旧部署。构建成功或 Preview 成功不满足此条件。
- 分页列出该项目全部部署，记录团队、项目、保留部署和待删除的精确 ID；只保留最新且已通过上述核验的正式部署，删除更早的正式部署和本次发布之前遗留的终态 Preview／失败／取消部署。保留正在构建、排队、较新的并行部署以及其他未合并分支的活跃 Preview；无法确认用途时报告阻塞，不猜测删除。
- 删除前重新核对正式域名绑定和当前正式部署，防止并行发布后删除正在服务的版本；若其他正式域名仍绑定旧部署，先停止并报告，不擅自迁移域名。使用精确部署 ID，禁止按项目名批量删除。
- 该规则是用户对今后 PodWiki 发布收尾清理的持续授权，无需每次重复确认；不包含删除项目、存储数据或清空 Recently Deleted。清理旧版本后无法直接回滚到该部署，需要重新部署历史提交。
- 清理后再次核对部署列表、正式域名和保留部署的 `READY` 状态；在被 Git 忽略的 `.cache/` 保存清理记录，并分别报告发布与清理结果。清理失败不得声称发布收尾全部完成。
- 删除成功不等于已核实配额释放；只有取得当前 Usage 中的 Deployment Storage 已用量和上限，才能报告剩余容量。此规则由执行发布的维护者落实，不代表已经安装了 Vercel 或 GitHub 后台自动清理任务。

## 网页查看与浏览器会话

- 查看任何网页（包括扫描、核验播客剧集，以及使用 Playwright 进行网页浏览或检查）时，使用本机已经登录的 Google Chrome 及其现有用户会话。
- 优先通过连接本机 Chrome 的浏览器扩展或受支持的现有会话连接操作；Playwright 也应连接该会话，不要默认启动临时 profile、无痕窗口、独立未登录浏览器或内置浏览器代替。
- 如果工具无法连接现有 Chrome 会话，先说明具体阻塞；不要静默切换到未登录会话并据此判断页面不可访问、内容不存在或没有更新。
- 复用登录态只改变访问上下文，不扩大用户授权的站点、账号、内容或操作范围；不得绕过付费、会员、私密、地区限制等访问控制，也不得把 cookies、tokens 或浏览器凭据写入日志、文档或 Git。
