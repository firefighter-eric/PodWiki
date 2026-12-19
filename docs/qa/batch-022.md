# QA Batch 022 Report (Episodes 106–110 / 238)

- **Reviewer**: Independent Gemini AI QA (5 parallel read-only subagents + main agent verification)
- **Scope**: 5 Chinese episodes (`moonuncle`, `latetalk`, `luoyonghao`, `xuhuazhe`)
- **Workflow Status**: Preserved (`metadata: verified`, `summary: draft`, `transcript: machine` — zero premature `reviewed` upgrades)

## Summary of Audited Episodes

| # | Episode ID | Structural | Reader Leaks | Edits Applied | Remaining Notes / Human Review |
| --- | --- | --- | --- | --- | --- |
| 106 | `moonuncle:bili-bv1s9u16ketq` | 7 H2, 67 ts, 0 missing | None | `summary.zh-CN.md:7`: `[00:43:30]`→`[00:27:01]` (founder self-improvement); `:52`: `团队目标`→`嘉宾自述`; `:67`: `[00:43:30]`→`[00:42:44] [00:43:23]`; `:79`: added `[00:57:42]` | All hashes match. Optional: last 5 min hiring/comp/benefits & `996` context. Flagged ASR: `姜胜华`/`姜正华`, `二十七乘二十四小时`. |
| 107 | `latetalk:178` | 7 H2, 104 ts, 0 missing | None | None required (0 missing timestamps, 0 factual errors) | All hashes match. Minor casing diff: `Recursive SuperIntelligence` (`README.md`) vs `Recursive Superintelligence` (`summary.zh-CN.md`). Optional: `NanoChat Speedrun` / `SOL Exact Bench`, `Sakana AI`, `术/道`. |
| 108 | `luoyonghao:bili-bv1ukm26zesf` | 7 H2, 163 ts, 0 missing | None | `summary.zh-CN.md:74`: `[02:28:56]`→`[02:28:05]` (Xianyu quote); `:115`: `[00:17:34]`→`[00:16:53]` (McFlurry start); `:196`: flagged `[02:15:07]–[02:15:29]` 6-line ASR loop, `[01:45:00]–[01:45:29]` 29s gap, `[01:54:46]` `受贿`→`受惠` | **Stale `refined.json` SHA-256** in `summary.zh-CN.md:191` (`46cb5049...` vs actual `3afba820...`). |
| 109 | `xuhuazhe:bili-bv1jxue66emy` | 7 H2, 114 ts, 0 missing | None | None required (0 missing timestamps, 0 leaks, faithful summary) | **Stale `refined.json` SHA-256** in `README.md:147` (`ff749c45...` vs actual `4b8eb9cb...`). Flagged ASR: `在Meta什么体验` (`Momenta`) at `[00:27:09]`. |
| 110 | `latetalk:177` | 7 H2, 97 ts (72 unique), 0 missing | None | `summary.zh-CN.md:45, :92`: specified `Block Attention Residuals` & `正交化/归一化`; `:68`: added `[01:49:20]` | All hashes match. Optional: highlight `NoPE` (`[00:40:12]`), MoE `896` experts top-16, SGLang `54 MB` KDA state. Flagged ASR: `NoPE`→`rope`, `1M`→`one billion` (1000×!), `38B` vs `48B`. |

## Validation

- Ran `uv run --no-sync python scripts/validate.py` and `git diff --check` before committing.
- Zero `reviewed` upgrades; zero edits to `transcript.zh-CN.md` or ASR JSON artifacts.
