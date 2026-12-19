# QA Batch 016 Report (Episodes 76–80 / 238)

- **Reviewer**: Independent Gemini AI QA (5 parallel read-only subagents + main agent verification)
- **Scope**: 5 Chinese episodes (`zhangxiaojun`, `yiqitietalk`, `alanshao`, `sv101`, `latetalk`)
- **Workflow Status**: Preserved (`metadata: verified`, `summary: draft`, `transcript: machine` — zero premature `reviewed` upgrades)

## Summary of Audited Episodes

| # | Episode ID | Structural | Reader Leaks | Edits Applied | Remaining Notes / Human Review |
| --- | --- | --- | --- | --- | --- |
| 76 | `zhangxiaojun:154` | 7 H2, 38 ts, 0 missing | None | **3 HIGH fixes** in `summary.zh-CN.md`: (1) removed fabricated `致良知`/`知行合一`/`斯多葛控制二分法`/`马可·奥勒留` claims (transcript only compares 《沉思录》/王阳明/佛教/基督教 as `修行`); (2) fixed reversed napkin-folding takeaway (`5 折改 4 折优化` → incomplete compromise leaving 5th fold to waiters, causing customer dissatisfaction); (3) replaced wrong timestamps `[00:24:49]`→`[00:33:18]`/`[00:17:33]`, `[02:04:56]`→`[02:29:08]`/`[02:34:52]`/`[02:36:57]`, `[01:48:09]`→`[01:47:58]`. Softened `拒绝硬编码` & `上海 40—50 人`. | **Stale `refined.json` SHA-256** in `README.md:130` (`913b6ab3...` vs actual `52bff77a...`). Optional expansion: 1M h ego-centric scaling law, `一个员工` workflow pivot, $350M exit / Instagram background, `强直性脊椎炎`. |
| 77 | `yiqitietalk:xiaoyuzhou-6ace0097e742e36efcc2599d` | 7 H2, 63 ts, 0 missing | None | `summary.zh-CN.md`: relabeled 5× `嘉宾主张` → `核心主张` (co-host `吴向东`) | **Stale `refined.json` SHA-256** in `README.md:208` (`4fdab372...` vs actual `ec1e547c...`). Unsegmented long lines at `L342` (92s) & `L402` (164s); heavy shoe-model ASR drift. |
| 78 | `alanshao:bili-bv1fchd6cew3` | 7 H2, 116 ts, 0 missing | None | `summary.zh-CN.md:58, :114`: clarified highway/toll analogy as host framing confirmed by Sun; `:67`: `[02:23:37]`→`[02:23:21]`; `:110`: `对话或 AI 问答` | All 4 `asr_artifacts` exist & `corrections.json` matches. Optional: add signature triad `孙学/黄毛/薄肌`. Flagged ASR: 7 unfixed `薄肌` variants, `孙雨辰`/`孙雪`, `John Logan`, `Suffle`→`SWIFT`. |
| 79 | `sv101:255` | 7 H2, 48 ts, 0 missing | None | `summary.zh-CN.md:7`: added `[00:28:24]` citation for `付款` | **Stale/truncated (63-char) `refined.json` SHA-256** in `README.md:155` (`bbdb56c8...` vs actual `14c1ca97...`). Flagged ASR: ~25× `Accio Work` variants, `Cloud Co Work`, `长城`→`长程`. |
| 80 | `latetalk:183` | 7 H2, 63 ts, 0 missing | None | `summary.zh-CN.md:26, :33, :40, :68`: `嘉宾主张`→`讨论要点` where body uses `对谈` | **Stale `refined.json` SHA-256** in `README.md:155` (`c5ad7e79...` vs actual `10989120...`). Flagged 30s gap (`01:16:19`–`01:16:49`) and internal Gemini Flash contradiction (`L757` vs `L759`). Optional: Grok/DeepMind/TML Inkling, RL data market, OpenAI Decisions API. |

## Validation

- Ran `uv run --no-sync python scripts/validate.py` and `git diff --check` before committing.
- Zero `reviewed` upgrades; zero edits to `transcript.zh-CN.md` or ASR JSON artifacts.
