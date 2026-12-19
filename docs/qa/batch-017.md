# QA Batch 017 Report (Episodes 81–85 / 238)

- **Reviewer**: Independent Gemini AI QA (5 parallel read-only subagents + main agent verification)
- **Scope**: 5 Chinese episodes (`svvector`, `moonuncle`, `latetalk`, `sv101`)
- **Workflow Status**: Preserved (`metadata: verified`, `summary: draft`, `transcript: machine` — zero premature `reviewed` upgrades)

## Summary of Audited Episodes

| # | Episode ID | Structural | Reader Leaks | Edits Applied | Remaining Notes / Human Review |
| --- | --- | --- | --- | --- | --- |
| 81 | `svvector:bili-bv1r2hu6deh1` | 7 H2, 40 ts, 0 missing | 1 minor (`田渊栋` leftover diff note) | `summary.zh-CN.md:48`: removed dangling `田渊栋` editorial leak → `单一嘉宾` | **Stale `refined.json` SHA-256** in `README.md:197` (`d6033b05...` vs actual `0cae5901...`). Speaker ID check needed for `Ed H. Chi` & `Bill Jia`. Optional: enterprise security, outcome-based pricing (`Questa`), co-design. |
| 82 | `moonuncle:bili-bv1mwhd6lee5` | 7 H2, 57 ts, 0 missing | None | `summary.zh-CN.md:64`: added `[01:32:57]` alongside host quote `[01:32:25]` | **Stale `refined.json` SHA-256** in `README.md:144` (`f8958ff9...` vs actual `2372cf00...`). Acquisition year slips in transcript (`Trulia`/`Tubi` both said as 2017). Optional: `Pure Global`/`Visual Med`, `Open Exam Preparation`, token subsidy coding plans. |
| 83 | `latetalk:182` | 7 H2, 110 ts (58 unique), 0 missing | None | `summary.zh-CN.md:94`: softened host outro phrasing (`保留了分歧，转述了“有的人”更悲观的判断`) | All 4 `asr_artifacts` exist (no per-artifact SHA-256 in README). Optional: `动念引线/Dayfold`, in-house post-training, 1–2 person parallel squads. Flagged ASR: `梁春奇`/`梁生奇`/`梁辰奇`, `包厢`→`猫箱`, `打针`→`打正`. |
| 84 | `sv101:254` | 7 H2, 56 ts, 0 missing | None | `summary.zh-CN.md:70`: added `[00:16:04]`; `:76`: added `[00:58:39] [00:59:10]` (electricity & processing); `:84–85`: shifted topic anchors to `[00:41:28]` & `[00:47:41]` | **Stale `refined.json` SHA-256** in `README.md:155` (`675c1dc8...` vs actual `5d3d1fa2...`). Flagged ASR: `提鱼`→`鳀鱼`, `禁止打到体育`→`禁止打捞鳀鱼`, `含水淡化`→`海水淡化`. |
| 85 | `sv101:253` | 7 H2, 114 ts (57 unique), 0 missing | None | `summary.zh-CN.md:11`: added `[00:04:14] [00:04:48]` for He Yunzhong intro & ALE | **Stale `refined.json` SHA-256** in `README.md:156` (`f3c11567...` vs actual `03018a09...`). Optional: SWE-bench Verified retirement & contamination (`00:48:39`), workflow-as-coding (`00:53:34`), weak-to-strong supervision (`00:10:49`). Flagged ASR: `McQuar`→`Mercor`, `书商`/`树商`→`数商`. |

## Validation

- Ran `uv run --no-sync python scripts/validate.py` and `git diff --check` before committing.
- Zero `reviewed` upgrades; zero edits to `transcript.zh-CN.md` or ASR JSON artifacts.
