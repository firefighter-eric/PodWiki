# QA Batch 018 Report (Episodes 86–90 / 238)

- **Reviewer**: Independent Gemini AI QA (5 parallel read-only subagents + main agent verification)
- **Scope**: 5 Chinese episodes (`latetalk`, `sv101`, `moonuncle`, `zhangxiaojun`)
- **Workflow Status**: Preserved (`metadata: verified`, `summary: draft`, `transcript: machine` — zero premature `reviewed` upgrades)

## Summary of Audited Episodes

| # | Episode ID | Structural | Reader Leaks | Edits Applied | Remaining Notes / Human Review |
| --- | --- | --- | --- | --- | --- |
| 86 | `latetalk:181` | 7 H2, 44 ts, 0 missing | None | `summary.zh-CN.md:42`: `大部分`→`绝大部分`; `:53`: broadened heading 5 to `内容电商与配送提速`; `:74`: closer paraphrase of `谦逊` | All hashes match. Optional: add timeline years (2016/2017/2018–19/2021 Mexico/2024–25). Flagged ASR: `shopping`/`SHOPPY`→`Shopee`, `216年`→`2016年`, `即使零售`→`即时零售`. |
| 87 | `sv101:251` | 7 H2, 125 ts (70 unique), 0 missing | None | `summary.zh-CN.md:22`: ordered `[01:15:07][01:15:57]` chronologically | **Stale `refined.json` SHA-256** in `README.md:156` (`146cd60a...` vs actual `a266298a...`). Optional: bypassing CUDA (`00:34:37`), China domestic/open-source ecosystem (`01:00:47`), Nvidia–Groq acqui-hire context. Flagged ASR: `Grok`→`Groq`, `Serwis`/`ThreeBras`→`Cerebras`. |
| 88 | `moonuncle:bili-bv1jcyp62e4n` | 7 H2, 60 ts, 0 missing | None | **HIGH** `summary.zh-CN.md:58`: replaced wrong timestamp `[01:30:04]` (previous startup) with `[01:34:28]` (simulation platform); `:81`: `[00:25:31]`→`[00:25:57]` (EDA/manufacturing start) | All hashes match. Optional: `AI 原生` chip design prediction, Nvidia execution moat. Internal Oracle/Sun year conflict already flagged in `编辑记录`. |
| 89 | `latetalk:180` | 7 H2, 54 ts, 0 missing | None | `summary.zh-CN.md:37, :51, :62, :66, :70, :72, :84–85`: tightened 7 timestamp anchors (`[00:01:00]`→`[00:01:12]`, `[00:24:02]`→`[00:24:06]`, `[00:28:32]`→`[00:28:48]`, `[00:35:30]`→`[00:35:48]`, `[00:37:33]`→`[00:38:03]`, `[00:41:01]`→`[00:41:02]`, `[00:15:01]`→`[00:15:11]`, `[00:16:02]`→`[00:16:12]`) | All hashes match. Optional: Tesla Optimus expectation gap (`00:45:30`), HKEX 18C threshold (`00:17:47`). Flagged critical ASR ambiguity: `智源` vs `智元`. |
| 90 | `zhangxiaojun:153` | 7 H2, 41 ts, 0 missing | None | None required (all 16 timestamps & claims verified accurate) | All hashes match. Optional: surface title claim (`OAI/Anth`), `New Lab` (`01:04:55`), robots/embodied AI (`01:57:54`). Flagged ASR: `Snowflake`→`Anthropic`, `杨振宁`/`严俊杰`→`杨植麟`/`闫俊杰`, `一亿多到三亿` (order-of-magnitude check). |

## Validation

- Ran `uv run --no-sync python scripts/validate.py` and `git diff --check` before committing.
- Zero `reviewed` upgrades; zero edits to `transcript.zh-CN.md` or ASR JSON artifacts.
