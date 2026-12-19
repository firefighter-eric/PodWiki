# QA Batch 015 Report (Episodes 71–75 / 238)

- **Reviewer**: Independent Gemini AI QA (5 parallel read-only subagents + main agent verification)
- **Scope**: 5 Chinese episodes (`yiqitietalk`, `zhangxiaojun`, `sv101`, `svvector`)
- **Workflow Status**: Preserved (`metadata: verified`, `summary: draft`, `transcript: machine` — zero premature `reviewed` upgrades)

## Summary of Audited Episodes

| # | Episode ID | Structural | Reader Leaks | Edits Applied | Remaining Notes / Human Review |
| --- | --- | --- | --- | --- | --- |
| 71 | `yiqitietalk:xiaoyuzhou-6ad89de4ef67611cac7a05ee` | 7 H2, 65 ts, 0 missing | None | `summary.zh-CN.md:51, :88`: `[01:41:44]` → `[01:41:04]` (Wu Xiangdong's actual quote on public opinion) | **Stale `refined.json` SHA-256** in `README.md:212` (`15fb2871...` vs actual `1619024e...`, defer to dedicated hash-audit PR). Flagged ASR: `梁甜甜`/`梁天`, `全卫`/`全退`, `场上去仇人，场下是妇女`, `拿不到四分钱`, `蹲房训练`. |
| 72 | `zhangxiaojun:155` | 7 H2, 44 ts, 0 missing | None | `summary.zh-CN.md:26`: tightened `"在高楼大厦上盖楼/继续往上盖"` paraphrase; `:47`: restored `看得远`; `:63`: added `[01:36:45]` & `[01:53:42]` | **Stale `refined.json` SHA-256** in `README.md:157` (`3bf6b13f...` vs actual `f77a58bf...`). Optional expansion: `农耕文明 vs 游牧文明`, embodied-AI critique (`Parrot`/`DJI`), `添可`, ~200亿 group revenue & overseas share. Flagged ASR: `王星星`, `泰迪凯`/`泰意凯`, `天可`, `巨生`, `小朋友`→`小鹏`. |
| 73 | `sv101:bili-bv1vwne6weyj` | 7 H2, 59 ts, 0 missing | None | `summary.zh-CN.md:36`: added `[00:50:23]` citation for `99.4%` vs `75%` pilot | **Stale `refined.json` SHA-256** in `README.md:84` (`a721abf5...` vs actual `284d0291...`). Optional expansion: Dyna Two throughput, Dyna 2.1 / Takumi, Silicon Valley peer comparison & ToB-vs-home. Flagged ASR: `2012年`→`2022年`, `WAM视觉动作模型`, `75%` vs `70%` pass rate, `inference`→`infra`, `disability`→`observability`. |
| 74 | `svvector:bili-bv135ng6kefq` | 7 H2, 40 ts, 0 missing | None | `summary.zh-CN.md:12, :20, :47`: un-conflated `技术主权` from hiding CoT / multimodality; `:63, :67, :75, :82`: tightened timestamps (`[00:31:03]`, `[00:02:59]`, `[00:05:41]`, `[00:19:12]`) | **Stale `refined.json` SHA-256** in `README.md:157` (`01c63de3...` vs actual `938de423...`). Flagged ASR: `LOM`, `carpax`, `IOI`, `login`→`lock-in`, `commercialized`→`commoditized`. |
| 75 | `svvector:bili-bv1dnjs66e44` | 7 H2, 39 ts, 0 missing | None | `summary.zh-CN.md:75`: named `Adaptive ML`; `:98`: clarified `PR速度具体数值` in `编辑记录` | **Stale `refined.json` SHA-256** in `README.md:157` (`d754d0ee...` vs actual `3d44e796...`). Optional expansion: HYSTA opening stats & Datadog YTD/top-10 claims. Flagged ASR: `华元`→`华源`, `SaaS complex`, `偶尔`→`Aurora`, `feature的视频`. |

## Validation

- Ran `uv run --no-sync python scripts/validate.py` and `git diff --check` before committing.
- Zero `reviewed` upgrades; zero edits to `transcript.zh-CN.md` or ASR JSON artifacts.
