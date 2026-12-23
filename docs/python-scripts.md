# Python 脚本用法

本页集中记录 PodWiki 的 Python 工具和推荐运行方式。所有命令都从仓库根目录执行。
第一次新增单集时，先按[单集端到端处理流程](./episode-processing.md)确定目录、元数据、
语言分组和停止点，再回到本页复制具体命令。

## 环境准备

项目使用 Python 3.12 和 `uv 0.9.16`。媒体获取还要求系统可执行文件 `ffmpeg`、
`ffprobe`；YouTube 处理另外要求 Deno 或 Node.js。正式本地 Qwen ASR 支持两条
明确路径：Apple Silicon（macOS 14+ `arm64`）上的 MLX，以及 Windows x86-64 上的
NVIDIA CUDA。其他平台可以整理元数据和已有文本，不能静默换用远端或付费 ASR。
前端最终门禁需要 Node.js 和 npm。

开始前先完成一次预检：

```bash
python3 --version
uv --version
ffmpeg -version
ffprobe -version
node --version
npm --version
```

只处理 Bilibili 且不运行前端时，Deno/Node.js 与 npm 不是下载阶段的必需项；
但交付完整仓库变更前仍需在具备 Node.js/npm 的环境运行 Web 门禁。

`asr`（MLX）与 `asr-cuda` extras 互斥。媒体和目标 ASR extra 在同一次 locked
命令中同步，避免后一次安装卸载前一次依赖；不能组合两个互斥的 ASR extras。
Apple Silicon/MLX 使用：

```bash
uv sync --locked --extra media --extra asr
uv run --no-sync hf --help
```

后续 MLX 命令默认使用 uv 的用户级共享缓存，并通过 `--no-sync` 避免 worker 运行期间
改写共享 `.venv`：

```bash
uv run --no-sync python <script> <arguments>
```

PowerShell 不提供 POSIX 的 `env`、`export` 或反斜杠续行。直接运行后续 `uv` 命令；多行命令可改成单行，或把示例中的 `\` 换成 PowerShell 反引号：

```powershell
uv run --no-sync python <script> <arguments>
```

Windows/CUDA 建议使用被 Git 忽略的独立环境。首次创建并锁定依赖时：

```powershell
uv venv --python 3.12 .cache/venvs/qwen-cuda
. .\.cache\venvs\qwen-cuda\Scripts\Activate.ps1
uv sync --active --locked --extra media --extra asr-cuda
```

正式 worker 直接使用
`.cache/venvs/qwen-cuda/Scripts/python.exe`，不要在长任务运行期间同步依赖。

所有平台默认使用 uv 的用户级共享缓存；可用 `uv cache dir` 查看位置。需要临时覆盖时，由操作者显式设置 `UV_CACHE_DIR`。模型下载默认使用 Hugging Face 官方入口；仅当官方入口在
当前网络不可达时，才临时设置 `HF_ENDPOINT` 镜像。镜像只是传输入口，不是上游真实性
证明；完整 commit pin、每个下载 payload 的 metadata/ETag 与重新计算的 SHA-256
只负责锁定和复现取得的本地 snapshot，来源信任仍以官方 Hub 为准。MLX 的
`mlx-community/<模型名>/<完整提交哈希>` 与 CUDA native 的 `*-pinned-v3` 目录都不得与缺少逐文件 metadata
的旧 snapshot/symlink cache 混用。

下载任何模型前，先初始化共享目录引用（macOS/Linux 和 PowerShell 均使用同一命令）：

```bash
uv run --no-sync python scripts/setup_shared_models.py
```

默认将 `.cache/models` 链接到当前用户的 `~/Models`；Windows 无符号链接权限时
使用目录 junction。可通过 `--shared-root <绝对路径>` 指定共享目录。新 checkout 也必须
执行这一步，不能假定 Git 忽略的链接已存在。

迁移已有本地模型前，先确认没有正在运行的模型下载或 ASR 任务。目标不存在时，脚本
以同一文件系统内的重命名迁移现有目录；目标已存在且本地目录非空时拒绝覆盖，先核对
模型版本与文件并处理冲突。跨文件系统迁移也会停止，不自动复制或删除权重。原路径
最终通过链接引用共享权重，下面的下载命令无需改动。

下载 Apple Silicon/MLX 使用的 Qwen3-ASR 和 ForcedAligner：

```bash
uv run --no-sync hf download \
  mlx-community/Qwen3-ASR-1.7B-8bit \
  --revision a8379a2e2f9e313c9292cdf1af4055ab56d50d55 \
  --local-dir .cache/models/mlx-community/Qwen3-ASR-1.7B-8bit/a8379a2e2f9e313c9292cdf1af4055ab56d50d55

uv run --no-sync hf download \
  mlx-community/Qwen3-ForcedAligner-0.6B-8bit \
  --revision 0e1a68e91d815300c7c9754b2a7639378b23db15 \
  --local-dir .cache/models/mlx-community/Qwen3-ForcedAligner-0.6B-8bit/0e1a68e91d815300c7c9754b2a7639378b23db15
```

Windows/CUDA 使用官方模型：

```powershell
& .cache/venvs/qwen-cuda/Scripts/hf.exe download Qwen/Qwen3-ASR-1.7B-hf `
  --revision bcd2b5b7f32b480ab5790554cfa8347f246a14f3 `
  --local-dir .cache/models/Qwen3-ASR-1.7B-hf-pinned-v3
& .cache/venvs/qwen-cuda/Scripts/hf.exe download Qwen/Qwen3-ForcedAligner-0.6B-hf `
  --revision c07281df297b9905d24a508279258cccf987a064 `
  --local-dir .cache/models/Qwen3-ForcedAligner-0.6B-hf-pinned-v3
```

## 脚本一览

| 脚本 | 用途 | 主要产物 |
| --- | --- | --- |
| `.agents/skills/podwiki-scan-episodes/scripts/build_episode_inventory.py` | 冻结扫描开始时的仓库单集身份和来源键 | `.cache/scans/.../inventory.json` |
| `.agents/skills/podwiki-scan-episodes/scripts/validate_scan_manifest.py` | 校验扫描覆盖、候选状态、计数和仓库去重 | 终端校验结果 |
| `scripts/acquire_media.py` | 获取一个已通过播客边界核实的公开 Bilibili/YouTube 视频版单集或小宇宙单集音轨 | `.cache/media/.../source.m4a` 与来源 sidecar |
| `scripts/import_bilibili_subtitles.py` | 从被 Git 忽略的登录态响应导入单个 Bilibili 中文 AI 字幕，并绑定公开免费来源身份 | tracked raw/refined 与中文逐段 Markdown |
| `scripts/fetch_bilibili_subtitle_body.py` | 用隐藏终端输入的完整临时地址获取单个已授权 Bilibili 中文 AI 字幕；不读取 cookies、不枚举节目 | 校验后的 ignored 字幕 JSON 正文 |
| `scripts/import_youtube_captions.py` | 导入单个公开 YouTube 发布者英文 `json3` 字幕及 Luna 子代理逐段中文译稿，支持导入既有平台、本地或网页译稿 | tracked raw/refined、中英逐段 Markdown、根目录翻译载荷（适用于另行生成的译稿） |
| `scripts/transcribe_qwen3_asr.py` | 使用 Qwen3-ASR 转写并强制对齐 | `raw.json`、`aligned.json` |
| `scripts/transcribe_qwen3_asr_cuda.py` | 在 Windows/NVIDIA CUDA 上使用官方 Qwen 模型转写并强制对齐 | `raw.json`、`aligned.json` |
| `scripts/render_asr_transcript.py` | 清理对齐结果并渲染逐字稿 | `refined.json`、`transcript.<language>.md` |
| `scripts/process_qwen3_asr_batch.py` | 串行处理一个或多个已缓存单集 | 每集完整 Qwen 产物与日志 |
| `scripts/transcribe_audio.py` | 生成 MLX Whisper 对比基线 | Whisper `raw.json` |
| `scripts/validate.py` | 校验内容、来源和 ASR 产物链 | 终端校验结果 |
| `scripts/audit_correction_migration.py` | 重放按集修正规则并校验旧产物等价性 | JSON 审计报告 |
| `scripts/setup_shared_models.py` | 建立项目 `.cache/models` 到本机共享模型目录的软链接或 junction | `.cache/models` 链接 |
| `scripts/asr_lineage.py` | 校验并记录本地 Hugging Face 模型 commit、ETag 与关键文件 SHA-256 | `model_identity` / `aligner_identity` 元数据 |
| `scripts/qwen3_asr_transformers_adapter.py` | 在无 Accelerate 环境下加载本地分片 Qwen3-ASR 权重并执行推理 | CUDA 原生推理适配层 |

### Bilibili 字幕正文的交互式备用获取

优先使用已授权浏览器的响应正文导出。浏览器没有该能力、但操作者能从当前视频
已激活的中文 AI 轨获得完整临时字幕地址时，可在本地终端运行备用下载器：

```bash
uv run --no-sync python scripts/fetch_bilibili_subtitle_body.py \
  --url https://www.bilibili.com/video/BV186pW6kEzU/ \
  --metadata-json .cache/intake/BV186pW6kEzU/source.metadata.json
```

该示例只适用于已获准的精确单集；其他单集必须使用自己的 BVID 和匹配 sidecar。
在隐藏提示中输入播放器刚加载的完整 `aisubtitle.hdslb.com/bfs/ai_subtitle/` 地址，
保留它的 `auth_key`。不要把临时地址发到聊天、写进命令参数、环境变量或脚本，也
不要使用“Copy as cURL”导出请求头。工具不读取或导出浏览器 cookies，不取得新签名。

工具仅在交互终端中接受隐藏输入；拒绝输入回显回退、其他域名、重定向、过大响应、
不匹配的来源、非中文 AI 字幕或不完整的时间覆盖。验证通过后只保存原始 JSON 正文
到 `.cache/intake/<BVID>/subtitle.zh-CN.ai.json`，已有不同文件不会被覆盖。它不下载
媒体、不创建单集、不更新索引，也不启动 ASR；随后仍须运行字幕 importer 和完整
收录流程。

这条备用路径需要操作者确认临时地址来自当前精确视频的中文轨；字幕正文通常不含
BVID，不能仅靠正文格式和时长自动证明绑定关系。新网络路径仍须用一次真实捕获和
importer 校验作为验收，离线测试通过不代表当前字幕已经下载。

### 从冻结的英文字幕导入缓存中文译稿

```bash
uv run --no-sync python scripts/import_youtube_captions.py \
  --url <canonical-youtube-video-url> \
  --episode-dir shows/<show-id>/episodes/<episode-folder> \
  --metadata-json .cache/intake/<source-id>/source.metadata.json \
  --source-json3 .cache/intake/<source-id>/caption.en.json3 \
  --translation-segments-json .cache/translations/<source-id>/translation.zh-CN.json
```

缓存译稿载荷的字段与完成检查见[处理流程第 8 节](./episode-processing.md#8-英文正式稿生成逐行中文译稿)。
新译稿交给 Luna 子代理逐段生成，记录模型标识及版本可见性。既有本地模型译稿保留固定版本。
三个缓存输入必须一起提供。平台原始译轨使用 `--translation-json3`，不能与缓存译稿
参数同时使用。替换已存在的不完整中文稿时额外加 `--replace-translation`；该模式保留
raw 与英文 Markdown 的原始字节，拒绝同时使用 `--overwrite`。

## 准备并校验扫描清单

扫描开始前，为每个节目生成一次仓库身份快照；它从节目和单集 front matter 提取
规范 URL、BVID/eid/GUID 等稳定来源键，用于精确去重，不把标题相似度当作身份：

```bash
uv run --no-sync python \
  .agents/skills/podwiki-scan-episodes/scripts/build_episode_inventory.py \
  --repository-root . \
  --show <show-id> \
  --output .cache/scans/<scan-id>/inventory.json
```

按扫描 skill 完成来源覆盖和逐项判定后，校验每个节目的 strict JSON 清单：

```bash
uv run --no-sync python \
  .agents/skills/podwiki-scan-episodes/scripts/validate_scan_manifest.py \
  .cache/scans/<scan-id>/scan.json \
  --repository-root .
```

校验器会拒绝重复 JSON key、非有限数字、错误汇总、仓库中已存在却声明为
`eligible-new` 的来源、缺少完整单集证据的候选，以及必需来源未完成却声明为
`complete` 的扫描；它还会拒绝比仓库 inventory 建议值更窄的增量窗口，以及未进入
四分类的发现面 URL。清单和 inventory 都留在被 Git 忽略的 `.cache/scans/`。

## 获取公开音轨

仓库规则允许在用户明确授权的平台、登录身份与来源范围内使用现有浏览器会话或
cookies 下载公开免费完整单集。当前 `scripts/acquire_media.py` 仍是匿名采集适配器，
不接收登录态；如果来源需要登录，必须改用能够安全使用现有会话、同时保留下述来源
身份、字幕、访问状态、媒体探测和 sidecar 契约的采集路径。当前没有满足契约的适配器
时，应报告技术阻塞，不能把登录态误报为政策禁止，也不能手工伪造 sidecar。cookie、
token 和浏览器配置不得作为命令文本输出，也不得写入日志、sidecar、Markdown 或 Git；
确需导出的临时副本只能放在 `.cache/credentials/`。

`acquire_media.py` 的每次调用只处理一个公开 Bilibili/YouTube 视频 URL 或小宇宙
单集 URL，不直接接收账号、播放列表、多 P、播客栏目页或受访问控制的内容。这个
技术输入契约不等于 PodWiki 收录资格：包括单个 BVID/视频在内，每个来源都必须先有
发布者的正面证据，证明它属于一个已核实播客且是该播客的完整正式单集。仅公开可见、
时长较长、多人访谈或标题含 `EP` 均不充分；证据缺失或有歧义时停在 metadata-only
intake，不下载媒体、不创建 tracked 单集。

用户明确授权扫描单一已核实播客后，先由
[扫描剧集 skill](../.agents/skills/podwiki-scan-episodes/SKILL.md) 在
`.cache/scans/<scan-id>/scan.json` 记录覆盖范围、候选与排除项。用户确认添加精确
候选后，再按[单集处理流程](./episode-processing.md)把批准子集冻结到
`.cache/intake/<show-id>/manifest.json`，由外层任务逐集串行调用本脚本；脚本本身
不会枚举栏目或在运行中扩展范围。Bilibili intake manifest 至少记录：

- 频道规范 URL 与 `mid`；
- 官方播客正片 `season_id`（存在时）与合集标题；
- 每集 BVID 和规范视频 URL；
- 使用公开 RSS 交叉核实时的 feed 规范 URL，以及每个 BVID 对应的 RSS GUID 和单集 URL；
- 来源 scan 路径与 SHA-256、冻结时间与白名单 `count`。

小宇宙 manifest 继续记录栏目规范 URL、PID、每集规范 URL 与 `eid`、冻结时间和
白名单总数。两种 manifest 都只能包含已逐集通过播客身份与完整正片门禁的条目。

传给脚本的 Bilibili 地址必须已经是
`https://www.bilibili.com/video/<BVID>/`。如果收到
`/festival/...?...bvid=<BVID>` 一类活动页，先提取查询参数中的 BVID 并改写成
上述规范视频地址；脚本会拒绝直接传入活动页。

```bash
uv run --no-sync python scripts/acquire_media.py \
  --url https://www.bilibili.com/video/BVID/ \
  --output .cache/media/<show-id>/<episode-folder>/source.m4a
```

脚本会规范化 URL，检查公开元数据，下载或续传音频，并用 `ffprobe`、时长、文件大小和 SHA-256 校验结果。未指定 `--metadata-output` 时，来源信息保存在音频旁的 `source.metadata.json`。

若 Bilibili 的公开视频页出现已知的 `Unable to extract initial state` extractor
兼容错误，但官方匿名 view、player 和 playurl API 对请求 BVID、aid、cid、page
均验证一致，脚本会从公开 DASH 清单中选择码率最高的匿名音轨作为回退。其他
extractor 或传输错误不会触发这条回退。回退要求 `state == 0`，并要求付费、
试看、充电专属和 upower 等关键访问字段全部显式为 `0`/`false`；字段缺失时
按拒绝处理。`no_reprint` 会作为来源边界记录但不等同于访问限制，`download`
字段也不构成处理授权。这个匿名适配器不会使用 cookies，也不会把临时签名媒体 URL
写入 sidecar。

只检查来源而不下载：

```bash
uv run --no-sync python scripts/acquire_media.py \
  --url https://www.bilibili.com/video/BVID/ \
  --output .cache/media/<show-id>/<episode-folder>/source.m4a \
  --metadata-only
```

先检查 sidecar 中的 `source.subtitle_languages`、
`source.automatic_caption_languages` 和
`source.platform_metadata.subtitle.tracks`。发现可用发布者字幕（如 YouTube 英文
`json3`）或已授权 Bilibili 中文 AI 字幕时，优先使用
`scripts/import_youtube_captions.py` 或 `scripts/import_bilibili_subtitles.py`
导入，不要绕过字幕直接启动 ASR。只有确认没有可用字幕且来源允许处理时，才下载音频。

已有音频默认不会被替换；只有明确需要覆盖时才使用 `--overwrite`。

已有音频缺 sidecar 时，只有已从独立记录核对出原音频 SHA-256 才能恢复：

```bash
uv run --no-sync python scripts/acquire_media.py \
  --url <canonical-url> \
  --output .cache/media/<show-id>/<episode-folder>/source.m4a \
  --metadata-only --repair-metadata \
  --expected-sha256 <64位小写SHA-256>
```

该模式拒绝已存在 sidecar、错误 hash、来源身份漂移和访问状态变化；它不修改音频，
不伪造未知历史 `acquired_at`，只记录实际 `verified_at` / `recovered_at` 与 legacy
恢复标记。普通下载使用可恢复 transaction journal 成对提交音频和 sidecar。

小宇宙输入必须是单集页，播客栏目页不能直接下载：

```bash
uv run --no-sync python scripts/acquire_media.py \
  --url https://www.xiaoyuzhoufm.com/episode/<episode-id> \
  --output .cache/media/<show-id>/<episode-folder>/source.m4a
```

脚本只读取无需登录即可访问的规范单集 HTML 与其中的 `__NEXT_DATA__`，拒绝页面或媒体
重定向，并核对 `eid`、单集自身 `pid`、嵌套栏目 `pid`、`mediaKey`、`media.id` 和 CDN
path。`media.id` 必须是 `<episode-pid>/<token>.m4a`，不能用外层栏目列表的 PID 覆盖
联播单集自己的身份。只有 `NORMAL`、`FREE`、`isPrivateMedia: false`、`PUBLIC` 四项均
明确成立，且 `media.xyzcdn.net` 的 M4A URL 与 enclosure 完全一致时才继续；付费、私密、
需要登录或字段缺失时，这个匿名适配器一律拒绝，也不会使用 cookie 或 token；这属于
当前脚本的技术边界，不是仓库对已明确授权登录态的政策禁止。即使处于已授权的单栏目
批量导入，每次调用也仍只下载 frozen manifest 中的一个规范单集 URL，并逐集执行
相同的公开状态和媒体身份校验。

如果 `__NEXT_DATA__` 明确暴露 transcript、subtitle 或 caption 文本、分段或 HTTPS
轨道 URL，脚本会在 `source.platform_metadata.subtitle` 中保留页面字段与规范化轨道，
并据此填充人工字幕或自动字幕语言列表。小宇宙页面常见的
`transcript.mediaId == media.id` / `transcriptMediaId == media.id` 只是音频身份占位，
不能据此声称存在字幕。未知候选字段、冲突标记、错误类型或没有公开文本/URL 的另一
裸 media ID 一律拒绝；脚本不会跟随字幕 URL，也不会调用需登录的字幕 API、cookie
或 token。发现规范化轨道后仍按上文 intake 契约停止，不启动音频 ASR。

每次采集会按固定顺序锁住最终音频和 metadata sidecar，直到音频探测、原子提升和 sidecar
原子写入全部结束，避免并发任务交错身份。小宇宙音频另在 staging 目标的系统级独占锁下，
先写入与媒体 URL 绑定的 partial 文件并实时限制总字节数。续传 checkpoint 原子记录 URL、
strong ETag、partial 大小和 SHA-256；每次续传前都会重算前缀哈希。只有 checkpoint 完整时才用 `Range`、
`If-Range`、精确 HTTP 206 和 `Content-Range` 续传，否则从零重下。请求固定为 identity
content encoding，编码响应、永久 4xx 与本地磁盘错误不会当作网络暂态重试。最终结果还会
用 `ffprobe`、发布页字节数、时长和 SHA-256 交叉校验；输出文件名必须使用小写 `.m4a`。

`--metadata-only` 遇到已有本地音频时，不会盲目复制旧 sidecar：它先校验规范 URL、旧
SHA-256 和当前 `eid`/`pid`/`media_id`，再重新探测大小与时长。任一身份或内容发生变化
都会拒绝复用并要求显式 `--overwrite`；没有本地音频时，新 sidecar 不写 `media` 字段。

## 处理单个 Qwen3-ASR 单集

Apple Silicon/MLX 上的中文单集使用 Qwen3-ASR 1.7B 8-bit 和
Qwen3-ForcedAligner 0.6B 8-bit：

```bash
env HF_HUB_OFFLINE=1 \
  uv run --no-sync python scripts/transcribe_qwen3_asr.py \
  --input .cache/media/<show-id>/<episode-folder>/source.m4a \
  --output shows/<show-id>/episodes/<episode-folder>/asr/qwen3-asr/raw.json \
  --aligned-output shows/<show-id>/episodes/<episode-folder>/asr/qwen3-asr/aligned.json \
  --model mlx-community/Qwen3-ASR-1.7B-8bit \
  --model-path .cache/models/mlx-community/Qwen3-ASR-1.7B-8bit/a8379a2e2f9e313c9292cdf1af4055ab56d50d55 \
  --aligner mlx-community/Qwen3-ForcedAligner-0.6B-8bit \
  --aligner-path .cache/models/mlx-community/Qwen3-ForcedAligner-0.6B-8bit/0e1a68e91d815300c7c9754b2a7639378b23db15 \
  --language Chinese --no-verbose
```

MLX 的 `--max-tokens` 表示每个实际静音择点块或最终自适应叶片的独立生成预算。worker
只解码整集一次，复用固定依赖 `mlx-audio 0.4.7` 的分块器得到精确初始计划，不再用
简单的 `ceil(audio_duration / chunk_duration)` 推算；静音择点可能提前边界，因此实际
初始块数可能更多。worker 随后在同一 model 上逐块调用 public
`generate(max_tokens=4096)`，并把嵌套 `chunk_duration` 设为实际块长加一个采样点，要求
每次调用恰好返回一个 segment。初始块未触顶时原样保留；只有结构、覆盖和 token
统计均合法但恰好达到 4096 的块，才丢弃该次文本并递归二分重试，不影响其他初始块。

自适应切点只使用未 padding 的 16 kHz mono PCM ownership；两侧都必须保留至少 20 秒。
worker 把有限浮点 PCM 按固定的 half-away-from-zero 规则量化为 PCM-s16，在所有合法
sample 切点上比较 100 ms 窗口的整数平方和能量；平局时依次选择更接近父区间中心、
再选择更靠左的 sample。根节点深度为 0；新 worker 最多在深度 3 的父节点执行第四次
split，因此最终叶片路径最长为 4。整集仍最多 64 次 adaptive split；不足 40 秒的
触顶叶片没有能同时保留两侧 20 秒的合法切点，或深度 4 叶片仍触顶时，都会整集失败且
不写 raw，不用更短片段继续碰运气。

新生成的 v2 raw 使用
`options.token_budget_scope: adaptive-bisect-per-leaf-v2`，并固定记录
`adaptive_max_depth: 4`。此前 `adaptive-bisect-per-leaf-v1` 固定为 depth 3；worker 和
中央 validator 继续按其已记录的 depth 3 只读验证，不改写旧 raw 或后续哈希链。
两代 scope 的 `generation_plan` 字段形状相同。其中
`planned_chunk_count` 是初始 silence plan 数 N，`final_leaf_chunk_count` 是最终叶片数 L，
`adaptive_split_count` 是 S，并要求 `L = N + S`；
`effective_total_token_budget = max_tokens_per_chunk * L`。固定的最小叶片、深度、次数、
能量窗口、量化和 tie-break 版本也写入 options。`generation_plan` 保存初始 sample 边界和
按初始顺序拼接的真实（不含 padding）ownership 经同一 half-away 量化后的
`pcm_s16le_sha256`，以及每次触顶父节点的路径、合法区间、切点、能量与 4096-token
证据；每个最终 segment 保存 root/path、精确 sample ownership 和小于 4096 的
`generation_tokens`。最终叶片 token 总和必须精确等于 `performance.generation_tokens`；
`attempt_generation_tokens` 另计被
丢弃父节点的 4096 token，`attempt_prompt_tokens` 也必须等于最终叶片与触顶父节点的
prompt token 总和，调用次数必须等于 `N + 2*S`。worker 和中央 validator 都会重放树
几何、核对文本拼接、预算、统计以及从 0 到真实音频末端的无缝覆盖。

中央 validator 会要求 lowercase SHA-256 commitment 和固定算法版本，但 CI 没有对应的
解码 PCM bytes，不能重算 commitment 或独立证明记录切点确为全候选最低能量；最低能量
选择由上述固定 worker 算法保证。正式提升前仍应在有媒体的环境核对 commitment，并抽查
adaptive seam 和 ForcedAligner 结果。旧
`per-planned-chunk-v1` precise v2 raw 保持原语义只读兼容；没有 scope marker 的旧
precise/markerless v2 raw 继续走既有整集预算门禁，CUDA raw 不使用 MLX 专用字段。

worker 和中央 validator 会在任何浮点换算前拒绝布尔值、非有限数、超出当前
`[0.001, 359999.999]` 秒时长、小于 1 秒或不小于 300 秒的 chunk，以及超出
JSON safe-integer 范围的采样数或 token 预算。MLX v2 的首段、相邻段和末端覆盖只容许
历史三位小数序列化造成的 1 ms 单边界误差；新 scope 直接保留 sample-derived 边界，
避免不足 1 ms 的合法末块被舍入为零长度。累计 gap 与 overlap 分别计算，不得相互抵消。

Windows/CUDA 正式流程优先使用下文的批处理入口。它会调用
`transcribe_qwen3_asr_cuda.py`，并在 tracked metadata 中保留官方 Hub ID：
`Qwen/Qwen3-ASR-1.7B-hf`、`Qwen/Qwen3-ForcedAligner-0.6B-hf`，engine 为
`qwen-asr-transformers`，backend options 为 `transformers-native` 并记录精确
Transformers 版本。直接调用 worker 只用于单集诊断；同样必须提供本地
输入、raw 与 aligned 输出，并遵守恢复/覆盖语义。

有效的 v2 `raw.json` 是转写检查点：缺少对齐产物时会从对齐阶段恢复；有效且身份匹配的
raw/aligned 会直接跳过。markerless legacy 只允许完整链被校验并只读跳过；markerless
raw 缺 aligned、CUDA pending raw 需要 reconciliation，或请求 `--realign` 时都会在加载
运行时前失败，并提示 `--retranscribe`。不能用当前模型缓存给历史 raw 回填身份；只有
已有 native v2 raw 才可 align-only/`--realign`，且必须同时验证 pinned model/aligner
本地路径。旧 qwen-asr v2 raw 需要新对齐时同样失败关闭并要求 `--retranscribe`，不能
把旧 ASR raw 与 native aligner 混合。

## 渲染逐字稿

对齐完成后，用同一次运行生成哈希关联的 refined JSON 和 Markdown。以下是 MLX 中文示例；
其他语言使用对应的 BCP 47 文件名和 `--language`：

```bash
uv run --no-sync python scripts/render_asr_transcript.py \
  --input shows/<show-id>/episodes/<episode-folder>/asr/qwen3-asr/aligned.json \
  --refined-output shows/<show-id>/episodes/<episode-folder>/asr/qwen3-asr/refined.json \
  --output shows/<show-id>/episodes/<episode-folder>/asr/qwen3-asr/transcript.zh-CN.md \
  --episode-id <show-id>:<episode-key> \
  --title "<episode-title>" \
  --engine mlx-audio \
  --model mlx-community/Qwen3-ASR-1.7B-8bit
```

手工渲染 CUDA 产物时，把 `--engine` 与 `--model` 分别改为
`qwen-asr-transformers` 和 `Qwen/Qwen3-ASR-1.7B-hf`。正常批处理会自动传入正确值。

不带替换参数时，输入 hash、engine/model 和 transcript hash 全部匹配的现有 pair 会
直接 no-op；不匹配则失败关闭。只有已明确限定单集时才使用 `--rerender`。如需术语
修正，在该集 `asr/corrections.json` 写入：

```json
{
  "schema_version": 1,
  "episode_id": "<show-id>:<episode-key>",
  "version": 1,
  "input_asr_sha256": "<aligned.json SHA-256>",
  "rules": [
    {
      "id": "verified-name",
      "match": "机器误写",
      "replacement": "核实名称",
      "reason": "publisher metadata and human review",
      "case_sensitive": true,
      "expected_hits": 1
    }
  ]
}
```

map 必须绑定精确 `input_asr_sha256`。规则按顺序执行 literal replacement，不接受未
登记 regex。每条规则必须声明正数
`expected_hits`；实际命中变化会失败关闭。refined 会记录 map 路径/SHA-256、版本、
完整规则、预期命中和实际命中数。批处理自动读取该固定路径；成对写入通过
transaction journal 恢复，不能留下新旧 refined/Markdown 混合状态。

旧 refined 不批量回写 map provenance，避免仅为迁移元数据改变 14 集 selected artifact
哈希。CI 运行 `python scripts/audit_correction_migration.py`，以 map 内 aligned SHA 和
56 次预期命中重放 14 集，并逐字节校验现有 run Markdown、逐字段校验 segments/blocks；
新渲染则直接把 map SHA、版本、预期/实际命中写入 refined。

四份 Qwen 产物全部校验通过后，才把 run Markdown 作为单集根目录的正式
`transcript.<language>.md`，并同步更新单集 README 的来源、哈希和 workflow 状态。

## 串行批处理

`process_qwen3_asr_batch.py` 会让每个单集运行在独立子进程中，避免连续长任务积累
Metal 统一内存或 CUDA 显存状态。重复传入 `--episode` 可以限制处理范围。
Apple Silicon/MLX 示例：

```bash
env HF_HUB_OFFLINE=1 \
  uv run --no-sync python scripts/process_qwen3_asr_batch.py \
  --backend mlx \
  --episode shows/<show-id>/episodes/<episode-folder> \
  --model-path .cache/models/mlx-community/Qwen3-ASR-1.7B-8bit/a8379a2e2f9e313c9292cdf1af4055ab56d50d55 \
  --aligner-path .cache/models/mlx-community/Qwen3-ForcedAligner-0.6B-8bit/0e1a68e91d815300c7c9754b2a7639378b23db15
```

Windows/CUDA 示例：

```powershell
& .cache/venvs/qwen-cuda/Scripts/python.exe scripts/process_qwen3_asr_batch.py `
  --backend cuda `
  --episode shows/<show-id>/episodes/<episode-folder> `
  --model-path .cache/models/Qwen3-ASR-1.7B-hf-pinned-v3 `
  --aligner-path .cache/models/Qwen3-ForcedAligner-0.6B-hf-pinned-v3 `
  --chunk-context 5
```

CUDA 的 120 秒参数表示每块独占的时间范围；worker 默认在两侧各增加 5 秒声学上下文。
重叠候选先完整转写、完整强制对齐，再以精确文本和时间约束的单一交接点分配边界；精确
锚点通常必须属于至少 3 个连续字符的匹配链；只有全局唯一的连续 2 字符匹配链，且两组
对齐时间差均不超过 250 ms 并记录严格置信证据时，才允许短链回退。aligned-gap 回退则要求整个空隙通过声学静音门禁。
短尾块会重新均分到最后两个归属区间，不会直接拼接两份重叠文字。找不到可靠交接点，或未对齐的长区间仍含持续活跃音频时，
本集失败关闭，不生成可选中的 complete 产物。raw checkpoint 会明确记录 `pending` / `complete`
归并状态；旧的无重叠产物必须使用 `--retranscribe` 更新。

coverage guard 会先汇总全部 chunk 的 owned alignment，再把全局并集裁剪到每个 ownership core；
覆盖区间与文字密度都来自全局相交 items，因此相邻 chunk 中跨越 core 边界的 item 仍能提供真实覆盖。
首部、内部或尾部的大空洞默认都要实际探测音频，持续活跃时拒绝。只有已经通过人工完整试听，
或有发布者章节、节目说明等证据确认是告别后的片尾时，才可对单个显式 episode 使用
`--realign --final-outro-exemption-seconds <seconds>`。该 CUDA-only 参数默认 `0`、最大 30 秒，
只豁免最后 core 的 trailing gap；必须在单集处理记录或 PR 说明中保留证据和实际秒数。
参数会写入 raw/aligned options 并受 raw SHA-256 lineage 约束。已有 v2 raw 缺少字段时
普通 resume 失败关闭；显式 `--realign` 会在其余 v2 lineage 完整匹配且新对齐通过后
安全升级该字段。markerless legacy raw 不适用该迁移，必须 `--retranscribe`。

`--backend cuda` 默认使用 `cuda:0`、`bfloat16`、SDPA、120 秒 chunk、batch size 1，
并按“ASR 模型完成并释放，再加载 ForcedAligner”的顺序控制显存。模型先从本地快照
加载到 CPU，再显式转移到指定 CUDA 设备，因此加载阶段需要容纳该模型权重的主机内存；
转移失败会终止，不回退到 CPU 推理。此单卡路径不再安装或调用 Accelerate。
Windows CI 使用缩小的 Qwen ASR/ForcedAligner 分片权重验证无 Accelerate 的加载路径。
native adapter 已有 mocked API 与恢复契约测试，但 NVIDIA RTX A2000 的 golden-output、峰值显存和
长音频实机资格仍待完成；通过前不能声称硬件验证或提升新产物。只有目标 GPU 确实
不支持 bf16 时才加 `--dtype float16`。同时提供 `--model-path` 与 `--aligner-path` 会强制设置
`HF_HUB_OFFLINE=1` 和 `TRANSFORMERS_OFFLINE=1`，禁止 worker 联网补取模型。

仓库同时包含中文和英文单集。批处理的 `--language` 与
`--transcript-language` 是整次运行共享的参数，默认值为 `Chinese` / `zh-CN`；
因此正式处理时必须按语言分组，并为每一集显式重复传入 `--episode`。不要在混合
语言仓库中省略 `--episode` 让脚本扫描所有缓存，更不要把这种全库扫描与
`--retranscribe` 或 `--realign` 组合。

技术上不传 `--episode` 时，脚本会发现所有已有缓存音频的单集；当前混合语言仓库
的正式流程不使用这个模式。对显式选中的同语言单集，它会串行启动 worker，在
`.cache/logs/qwen3-asr/` 保存每集日志，继续处理其他单集，并在任一单集失败时
最终返回非零状态。

默认按中文语音处理并生成 `transcript.zh-CN.md`。处理英文等其他语言时，同时
传入 ASR 使用的语言名称和用于产物文件名的 BCP 47 标签。以下继续以 MLX 为例；
Windows/CUDA 命令追加相同的两个语言参数即可：

```bash
env HF_HUB_OFFLINE=1 \
  uv run --no-sync python scripts/process_qwen3_asr_batch.py \
  --backend mlx \
  --episode shows/<show-id>/episodes/<episode-folder> \
  --language English --transcript-language en \
  --model-path .cache/models/mlx-community/Qwen3-ASR-1.7B-8bit/a8379a2e2f9e313c9292cdf1af4055ab56d50d55 \
  --aligner-path .cache/models/mlx-community/Qwen3-ForcedAligner-0.6B-8bit/0e1a68e91d815300c7c9754b2a7639378b23db15
```

## MLX Whisper 基线

MLX Whisper 只用于保留已有基线或显式对比，不作为当前中文单集的默认正式逐字稿：

```bash
uv run --no-sync python scripts/transcribe_audio.py \
  --input .cache/media/<show-id>/<episode-folder>/source.m4a \
  --output .cache/benchmarks/<show-id>/<episode-folder>/whisper/raw.json \
  --model mlx-community/whisper-large-v3-turbo-q4 \
  --language zh
```

Whisper worker 会在写入前拒绝 `NaN`、`Infinity` 或不可序列化值，并且拒绝任何不在
`.cache/benchmarks/` 下的输出路径。既有两份历史 raw 中的 `avg_logprob: NaN` 已
规范为 JSON `null`，没有改动文本或时间戳。新结果仍只用于显式实验对比，不得选择、
提升或提交为正式 run。

## 校验

运行单元测试：

```bash
uv run --no-sync python -m unittest discover -s tests -v
```

校验 Markdown、规范来源 URL、严格 JSON、Qwen 产物路径及 SHA-256 lineage：

```bash
uv run --no-sync python scripts/validate.py
uv run --no-sync python scripts/audit_correction_migration.py
```

首次 checkout 或 lockfile 变化后先安装锁定依赖：

```bash
npm --prefix apps/web ci
npm --prefix apps/web exec -- playwright install --with-deps chromium
```

然后确认内容能够被前端严格加载并完成生产构建：

```bash
npm --prefix apps/web run check
npm --prefix apps/web audit --audit-level=high
```

最后还应运行 `git diff --check`，检查 `git status --short`，并确认根 README 的三列
节目介绍表中，播客名称链接已核实的首选发布者页面，节目页链接本地节目 README。
根 README 的单集表格采用“标题、访谈人物、播客名称、日期、总结、逐字稿”六列，
节目 README 的单集表格仍采用“标题、播客名称、日期、总结链接、逐字稿链接”五列，
且两处内容已经同步。根表的访谈人物来自单集 front matter 中 `role: guest` 的参与者；
多位嘉宾使用顿号分隔。selected 为英文时，两级索引的逐字稿单元格都必须同时链接
selected 英文稿与对应中文译稿。

完整编排顺序见[单集端到端处理流程](./episode-processing.md)，更新发现与候选清单见
[PodWiki 扫描剧集 skill](../.agents/skills/podwiki-scan-episodes/SKILL.md)，精确单集的
恢复语义和来源限制见
[PodWiki 添加剧集 skill](../.agents/skills/podwiki-add-episodes/SKILL.md)，内容字段和
状态定义见[内容标准](./content-standard.md)。
