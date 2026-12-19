# QA Batch 021 Report (Episodes 101–105 / 238)

- **Reviewer**: Independent Gemini AI QA (5 parallel read-only subagents + main agent verification)
- **Scope**: 5 Chinese episodes (`zhangxiaojun`, `latetalk`, `svvector`, `sv101`)
- **Workflow Status**: Preserved (`metadata: verified`, `summary: draft`, `transcript: machine` — zero premature `reviewed` upgrades)

## Summary of Audited Episodes

| # | Episode ID | Structural | Reader Leaks | Edits Applied | Remaining Notes / Human Review |
| --- | --- | --- | --- | --- | --- |
| 101 | `zhangxiaojun:xiaoyuzhou-6a8472b95aeb2a5712e8de78` | 7 H2, 99 ts, 0 missing | None | `summary.zh-CN.md:62`: `看编程课程`→`做编程竞赛（也看过编程课程）`; `:76`: added `[01:01:46]`; `:104`: `Johnson（待核听是否为Jonathan）` | **Stale `refined.json` SHA-256** in `README.md:222` (`c6a9a4a2...` vs actual `6cb20f7e...`, defer to dedicated hash-audit PR). Flagged ASR: `StarBaker`/`Strawberry`, `张德粉`, `苏林浩`. |
| 102 | `latetalk:179` | 7 H2, 46 ts, 0 missing | None | `summary.zh-CN.md:42–43`: separated Zhang Yiming's claim from editors'/practitioners' org-incentive synthesis; noted Seed 2.1 prior-distillation report caveat | All hashes match. Optional: `AI数据和安全` dept reorg, Anthropic 4 named labs / 28.8M claim, $1.5B book settlement, DeepSeek V4 Flash 8/10 tasks. Flagged ASR: `Fable`/`Cloud`, `C的`, `豪末`/`顾伟浩`. |
| 103 | `svvector:bili-bv1mjbu6rets` | 7 H2, 65 ts, 0 missing | None | `summary.zh-CN.md:36`: `他披露`→`他回忆公开口径的`; `:38, :45, :52`: added `[00:13:13]`, `[00:23:34]`, `[00:25:25]`, `[00:35:50]`; `:57`: distinguished Fireworks `1—2 年` vs broader market `至少在未来一年` | All hashes match. Optional: `Fireworks Nexus`, `$100M→$1B` revenue claim, GAAP vs ARR nuance. Flagged ASR: `closed code AR...` polarity reversal at `[00:17:47]`, `Docsimly`/`Hedy`. |
| 104 | `sv101:bili-bv1gqgg6yey5` | 7 H2, 68 ts, 0 missing | None | `summary.zh-CN.md:13, :26, :33–34, :40`: separated host four-step prompt from guest remarks; added `[00:53:44]`, `[01:26:27]`, `[01:29:42]`, `[00:25:26]`, `[00:38:24]` | All hashes match. Optional: guest startup disclosure (`Unreal Labs AI` / `Reasonable Labs`), Google/OpenAI/Anthropic science comparison, Lean / proof glut. Flagged ASR: `张Jumper`, `Peter Shorter`, `瓜古猜想`. |
| 105 | `zhangxiaojun:150` | 7 H2, 76 ts, 0 missing | None | `summary.zh-CN.md:70, :96, :120`: `Nemo`→`Nemotron` (3×); `:78`: credited `zero-billion-dollar business` to Jensen Huang; `:59, :66, :102`: added `[02:33:15]`, `[02:57:40]`→`[02:59:00]`, `[00:02:32]`→`[00:04:09]` | All hashes match. Optional: Cosmos 3 dual-tower architecture, `Alpamayo`/`GR00T`, NVIDIA culture stories. Flagged ASR: `骚扰`→`Sora`, `Nemo创`/`Nemo 突`→`Nemotron`, `鬼脸`→`gradient`. |

## Validation

- Ran `uv run --no-sync python scripts/validate.py` and `git diff --check` before committing.
- Zero `reviewed` upgrades; zero edits to `transcript.zh-CN.md` or ASR JSON artifacts.
