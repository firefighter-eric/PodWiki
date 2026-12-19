# QA Batch 019 Report (Episodes 91–95 / 238)

- **Reviewer**: Independent Gemini AI QA (5 parallel read-only subagents + main agent verification)
- **Scope**: 5 Chinese episodes (`luoyonghao`, `sv101`, `zhangxiaojun`, `svvector`)
- **Workflow Status**: Preserved (`metadata: verified`, `summary: draft`, `transcript: machine` — zero premature `reviewed` upgrades)

## Summary of Audited Episodes

| # | Episode ID | Structural | Reader Leaks | Edits Applied | Remaining Notes / Human Review |
| --- | --- | --- | --- | --- | --- |
| 91 | `luoyonghao:036` | 7 H2, 77 ts, 0 missing | None | **2 sponsor-ad timestamps fixed** in `summary.zh-CN.md`: `[00:29:01]`→`[00:29:10]`, `[00:57:01]`→`[00:57:13]`; plus `[01:17:01]`→`[01:17:07]`, `[03:11:02]`→`[03:11:23]`, `[00:25:01]`→`[00:25:18]`, `[01:08:31]`→`[01:08:32]`, `漏开的瓶盖`→`漏开的啤酒瓶` | All hashes match. Optional: foreign media coverage arc (`WashPost`/`Reuters`/`CNN`/CCTV). Flagged ASR: `卢老师`, `木鸡`, `蔡大叔子`, `电影对top`. |
| 92 | `sv101:250` | 7 H2, 78 ts, 0 missing | None | `summary.zh-CN.md:70`: corrected overstated 2027 launch stance (host cited 2027, guest did not commit to a date); `:82–83`: shifted nav anchors to `[00:41:44]` & split `[00:48:13]` / `[00:49:16]` | All hashes match. Optional: human genetic resources localization, TSA/TAA/neoantigen three-track strategy. Heavy `Moderna`/`mRNA`/`LNP` ASR variants. |
| 93 | `sv101:bili-bv1gyhf6wedd` | 7 H2, 84 ts, 0 missing | None | `summary.zh-CN.md:21`: `初始化`→`具体训练差异`; `:29`: `[00:05:07]`→`[00:05:16]`; `:35`: `[00:08:17]`→`[00:08:35]` | All hashes match. **Severe Bilibili AI subtitle gibberish** in cold open (`[00:00:00]`–`[00:01:57]`) & **truncated ending** (`[00:52:41]`–`[00:52:46]`). Optional: `CausalGym`, `Transluce`/`Weird Chat`, `Assistant Axis`. |
| 94 | `zhangxiaojun:152` | 7 H2, 100 ts, 0 missing | None | **HIGH** `summary.zh-CN.md:3`: synced stale `transcript.zh-CN.md` SHA-256 (`10f92f3e...` → `60e12045...`); `:40`: noted Attention Residuals carried over from prior paper; `:46`: added K3 value-range bucketing/histogram distinction; `:88`: `[00:19:36]`→`[00:19:27]`; `:100`: `[01:33:29]`→`[01:33:52]` | All `README.md` hashes match. Optional: why K3 omitted sparse attention (`01:04:04`), `SiTU-GLU` naming, `Native Vision`. Flagged ASR: `1.04B`→`104B`, `100P`→`100B`, `RESNET`→`RetNet`. |
| 95 | `svvector:bili-bv1quhl6getq` | 7 H2, 96 ts, 0 missing | None | `summary.zh-CN.md:41`: preserved Zhou Mo's pushback on Meta "refusing to sell compute" (`[00:33:51] [00:37:34]`); `:36`: added `[00:29:07] [00:29:51] [00:30:17]`; `:80`: `[00:20:00]`→`[00:20:08]`; `:86`: `[00:46:04]`→`[00:46:06]` | All hashes match. Optional: Nvidia/memory-markup decoupling (`01:24:12`), Microsoft positive FCF advantage (`00:19:09`). Flagged ASR: `降价`→`加价` polarity inversion at `[01:25:09]`, 9s dropped clause at `[01:17:35]`–`[01:17:44]`. |

## Validation

- Ran `uv run --no-sync python scripts/validate.py` and `git diff --check` before committing.
- Zero `reviewed` upgrades; zero edits to `transcript.zh-CN.md` or ASR JSON artifacts.
