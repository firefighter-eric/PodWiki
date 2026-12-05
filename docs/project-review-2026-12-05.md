# PodWiki 项目全面审计与改造记录

日期：2026-12-05
范围：规模化瓶颈、搜索与静态构建性能、安全与校验契约、Python 工程化与模块化、Web 可访问性与 E2E、仓库体积治理。

> 基线说明：本文的体积、构建耗时与门禁数字对应本轮审计与改造时的 11 档播客、228 集可发布单集快照（起点提交 `1de4511`，收口提交 `d216c78`）。

## 审计背景

自 2026-08-08 首轮审计（5 档、43 集）以来，仓库内容增长 5.3 倍至 11 档、228 集（963 个 Markdown、170 条 Qwen ASR 链）。原有正确性与供应链门禁保持良好，但规模化红线与工程债务开始显现：

- `/api/search` 函数 trace 已达 19.76 / 30 MiB，按当前增速约 350–360 集即会触发 30 MiB 门禁阻断构建；
- `RootLayout` 将全部 228 条侧栏单集内联进每个静态 HTML 与 `.rsc`，导致 `.next/server/app` 膨胀至 764 MB；
- `shows/` 工作区达 990 MB，其中 170 个未压缩 `aligned.json` 占 729.06 MB（~79.5%）；
- `scripts/validate.py` 游离在 CI `mypy` 之外并积累 44 处类型错误，且缺少 `youtube-subtitles` 产物链完整校验。

## 改造清单与合并 PR

| PR | 提交 | 级别 / 主题 | 核心改动 |
| --- | --- | --- | --- |
| [#89](https://github.com/firefighter-eric/PodWiki/pull/89) | `7414a88` | **P0 + P1** | 搜索改为二进制 Brotli-9（`.generated/search-index.json.br`）+ manifest + int32 Bigram 倒排预过滤 + 共享中文字符串引用；新增静态 `/api/sidebar-episodes` 解耦 `RootLayout` 侧栏；修复 `import_youtube_captions.py` `--run-id` 路径穿越与 Windows POSIX 路径；新增 `validate_youtube_subtitle_chain()` 并修复 Bilibili `None == None` 校验 bug；清零 `validate.py` 44 处 `mypy` 错误并全量接入 CI；Web 增加生产构建期进程级缓存、前置本地宋体并取消非关键字体 `preload`、配置 5 项 HTTP 安全头、解耦测试硬编码计数 |
| [#91](https://github.com/firefighter-eric/PodWiki/pull/91) | `58fd7fe` | **P2** | `audit_correction_migration.py` 取消中文文件名硬编码；`render_asr_transcript.py` 拒绝 `bool` / `hours > 99` / 多行标题；修复 5 处原子写异常泄漏 `.tmp` 并补齐 `fsync`；`fetch_bilibili_api` 加 `RejectRedirects` / 16 MiB 上限 / 严格 JSON；`setup_shared_models.py` 校验 Windows junction 路径元字符；Web 长列表加 `prefetch={false}`、统一 `AppShell` 滚动锁、修复 combobox/radio/dialog a11y、冻结 `unified()` 管线、`findNearestTranscriptSegment` 改 `O(log S)` 二分查找、`generate-search-index.mjs` 补 `realpathSync` 校验；同步 `docs/python-scripts.md` |
| [#92](https://github.com/firefighter-eric/PodWiki/pull/92) | `9b0c6cd` | **P3 + 文档** | `pyproject.toml` 启用 Ruff `B` + `UP` 规则并清零 55 处告警；移除 `motion` 依赖改用纯 CSS + `prefers-reduced-motion`；补全 11 档节目 `showOrder` 与 `sidebarShowTagLabels`；统一 6 集 frontmatter 状态字段引号；同步更新 `AGENTS.md`、`docs/episode-processing.md` 与 `README.md` |
| [#94](https://github.com/firefighter-eric/PodWiki/pull/94) | `bb4a5f4` | **共享模块 + E2E** | 抽离 `scripts/podwiki_io.py`（统一严格 JSON、`.json.gz` 透明读取、`fsync` 原子写，附 `tests/test_io.py`）与 `apps/web/lib/reader-copy-core.mjs`（消除搜索生成器与阅读器双份清洗逻辑）；`apps/web/e2e/reader.spec.ts` 新增侧栏范围保持、偏好持久化、`?view=transcript` 308 重定向与 404 回归测试 |
| [#95](https://github.com/firefighter-eric/PodWiki/pull/95) | `2f022ea` | **Python 模块化** | 采用 Facade + 显式 re-export 模式抽离 `scripts/podwiki_validate/markdown_contracts.py`（-336 行）与 `scripts/podwiki_cuda/audio.py`（-91 行），保持全部 CLI 与单元测试 100% 兼容 |
| [#96](https://github.com/firefighter-eric/PodWiki/pull/96) | `d216c78` | **P0-3 存储治理** | 实现确定性 gzip-9（`mtime=0`）`aligned.json.gz` 读写与校验全链路，并通过 `scripts/compress_aligned_artifacts.py` 无损压缩全部 170 集 `aligned.json`（729.06 MB → 88.05 MB，压缩率 12.1%） |

## 改造前后实测对比

| 维度 | 改造前（`1de4511`） | 改造后（`d216c78`） | 变化 |
| --- | ---: | ---: | --- |
| `shows/` 工作区体积 | 990 MB | **349 MB** | **-64.7%（-641.02 MB）** |
| 170 集 `aligned` 产物总计 | 729.06 MB（`.json`） | **88.05 MB（`.json.gz`）** | **压缩率 12.1%** |
| `/api/search` 函数 trace | 19.76 / 30 MiB | **13.07 / 30 MiB** | **-33.9%** |
| 搜索压缩包体 | 18.07 MiB（gzip-9 + base64） | **11.38 MiB（二进制 Brotli-9）** | **-37.0%** |
| `.next/server/app` 静态产物 | 764 MB | **667 MB** | **-97 MB** |
| `/shows.html` 单页体积 | 677 KB | **468 KB** | **-30.9%** |
| 476 静态页构建耗时 | 13.1 s | **3.6–3.7 s** | **提速 3.6×** |
| Python `mypy` 覆盖 | 13/16 文件（`validate.py` 44 错） | **22/22 文件（0 错）** | **100% 全量覆盖** |
| Ruff 规则集 | `E4,E7,E9,F` | **`E4,E7,E9,F,B,UP`（0 错）** | 补齐 bugbear 与 pyupgrade |
| 自动化测试 | 478 Py / 97 Web / 11 E2E | **486 Py / 99 Web / 15 E2E** | 全部通过 |
| 前端运行依赖 | 含 `motion`（+4 包） | **移除 `motion`**，0 高危漏洞 | 更轻量 |

## 线上生产核验

- 正式部署：`dpl_24sAKKbBVoCW71DsFrVSx1BSVP9E`（`READY`，`target: production`，提交 `d216c78c26ef8f42cccf9e0469b05464b994d47c`），正式域名 `podwiki.vercel.app` 绑定正常（`aliasError: null`）。
- 线上端到端核验通过：
  - `GET https://podwiki.vercel.app/shows` 返回 `HTTP/2 200` 及全部 5 项基线安全响应头；
  - `GET https://podwiki.vercel.app/api/sidebar-episodes` 返回全部 228 条侧栏单集；
  - `GET https://podwiki.vercel.app/api/search?q=田渊栋` 返回 10 条命中结果。

## 后续演进关注点

- **500+ 集时的搜索架构**：Brotli-9 压缩已将 30 MiB trace 上限推高至 ~550 集；若继续翻倍，可迁移至构建期倒排分片或外部全文检索服务。
- **单文件持续拆分**：已建立 `scripts/podwiki_validate/` 与 `scripts/podwiki_cuda/` 子包边界，后续修改 `validate.py` 或 `transcribe_qwen3_asr_cuda.py` 时可继续按职责迁入子模块。
