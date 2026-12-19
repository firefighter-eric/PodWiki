# QA Batch 020 Report (Episodes 96–100 / 238)

- **Reviewer**: Independent Gemini AI QA (5 parallel read-only subagents + main agent verification)
- **Scope**: 5 Chinese episodes (`xuhuazhe`, `moonuncle`, `latetalk`, `sv101`, `yiqitietalk`)
- **Workflow Status**: Preserved (`metadata: verified`, `summary: draft`, `transcript: machine` — zero premature `reviewed` upgrades)

## Summary of Audited Episodes

| # | Episode ID | Structural | Reader Leaks | Edits Applied | Remaining Notes / Human Review |
| --- | --- | --- | --- | --- | --- |
| 96 | `xuhuazhe:bili-bv1rs8i66eng` | 7 H2, 77 ts, 0 missing | None | `summary.zh-CN.md:28`: `现场面试时`; `:42`: `7×24 小时` & `[00:19:47]`; `:69`: tightened data-vs-architecture wording; `:71`: `Best Paper Honorable Mention`; `:88`: credited `Figure 03` quote | All 4 SHA-256 hashes match. Flagged ASR: `[00:22:49]` `human data` vs `teleop` polarity, `[00:25:23]` `lower double digit number`. |
| 97 | `moonuncle:bili-bv1f1846peyt` | 7 H2, 66 ts, 0 missing | None | **HIGH** `summary.zh-CN.md:7`: `二十余年`→`十余年的系统研究与八年教学经历`; `:29`: separated Project 1 (*Do Not Blame Users* fault injection) from Project 2 (`PCheck`); `:43`: added SREGym student-initiated & ~90% estimate caveats | All hashes match. Optional: UIUC sabbatical/NSF cuts, *Do Not Blame Users* anecdote, AI paper reform (`00:41:32`). |
| 98 | `latetalk:bili-bv1wq8y63eyg` | 7 H2, 74 ts, 0 missing | None | `summary.zh-CN.md`: fixed 4 MED timestamps (`[00:25:19]`→`[00:23:32]`, `[00:36:20]`→`[00:35:17]`, `[00:53:09] [00:55:19]`→`[00:57:25] [00:59:25]`, added `[00:30:44]` & `[01:04:55]`) | All hashes match. Optional: `慧思开物` platform, world-model inference speed, Pelican Unify vs Cosmos 3. Flagged ASR: `天胡`/`我悟`, `VLA`/`VLM`, `具身`. |
| 99 | `sv101:249` | 7 H2, 72 ts, 0 missing | None | `summary.zh-CN.md`: `[00:20:31]`→`[00:20:50]` (OpenClaw), `[00:43:34]`→`[00:43:03]` (nav), `[00:09:39]`→`[00:07:20]`, `[00:37:24]`→`[00:36:55]`, added training-data mimicry & call-frequency caveats | All hashes match. Recording date `2026-07-04` vs publish `2026-08-20`. Optional: Slock angel disclosure, prod DB deletion story, Jevons' paradox. |
| 100 | `yiqitietalk:21` | 7 H2, 42 ts, 0 missing | None | **3 HIGH timestamp fixes** in `summary.zh-CN.md` (shifted publisher chapters): `[01:33:11]`→`[01:28:38]`, `[01:00:04]`→`[00:54:19]`, `[00:26:00]`→`[00:26:45]`; plus `[00:33:07]`→`[00:33:11]`, `[00:31:46]`→`[00:31:00]`, `[01:12:56]`→`[01:11:09]`, `[00:03:59]`→`[00:03:32]` | All hashes match. Publisher title typo `到到` preserved. Third co-host (`孙老师`/`孙老板`) missing from `README.md` `participants`. Optional: Oura Ring / Eight Sleep / hypoxic chamber segment. |

## Validation

- Ran `uv run --no-sync python scripts/validate.py` and `git diff --check` before committing.
- Zero `reviewed` upgrades; zero edits to `transcript.zh-CN.md` or ASR JSON artifacts.
