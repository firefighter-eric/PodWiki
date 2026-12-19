# QA Batch 014 Report (Episodes 66–70 / 238)

- **Reviewer**: Independent Gemini AI QA (5 parallel read-only subagents + main agent verification)
- **Scope**: 5 Chinese episodes (`luoyonghao`, `sv101`, `latetalk`, `moonuncle`)
- **Workflow Status**: Preserved (`metadata: verified`, `summary: draft`, `transcript: machine` — zero premature `reviewed` upgrades)

## Summary of Audited Episodes

| # | Episode ID | Structural | Reader Leaks | Edits Applied | Remaining Notes / Human Review |
| --- | --- | --- | --- | --- | --- |
| 66 | `luoyonghao:xiaoyuzhou-6aea8204c96c8942ec16ee88` | 7 H2, 77 ts, 0 missing | None | `summary.zh-CN.md`: 7× `电动滑板`/`滑板` → `电动滑板车`/`滑板车` | **Stale `refined.json` SHA-256** in `README.md:227` (`469b2541...` vs actual `aed01e02...`, left by `d216c78`; defer to dedicated hash-audit PR). `README.md:214` has stale pre-BVID prose contradicting `sources:` (`BV1Pqxm6CEmt`). Flagged ASR: `[03:14:11]` `八千左右` (likely `八块`), `[02:03:50]` `失控` (`伺服控`/`直控`), `王成`/`王晨`/`红山`. |
| 67 | `sv101:bili-bv1l4xh6jeqo` | 7 H2, 50 ts, 0 missing | None | `summary.zh-CN.md:36`: added `[00:29:30]` citation for `跨 8 国` | Optional expansion: `自由的鸟`/Megarobotics/Eaton arc, 250× ARR & 2M h self-reported scale, Jan 2026 vendor pivot. Heavy Bilibili AI subtitle ASR errors (`1212个小时`, `百分之XGVT`, `face book AI`, `姚操`, `乌米`). |
| 68 | `sv101:257` | 7 H2, 117 ts (120 refs), 0 missing | None | `summary.zh-CN.md`: appended `编辑记录` notes for `[00:24:06]` *Abundance*/Aldous Huxley clash, `[01:32:57]` `中强人`, `[01:33:58]` DeepSeek post quote, and systematic `EA`→`AI` / `癌症`→`AI中` / `Trump`→`全部的` / `DOGE`→`都是` ASR errors | Optional: add Pause AI / AI populism & DeepSeek open-source nuance to main body. |
| 69 | `latetalk:184` | 7 H2, 52 ts, 0 missing | None | `summary.zh-CN.md:55`: added `可靠性`; `summary.zh-CN.md:106`: corrected overstatement about correction-rules file in `编辑记录` | Optional expansion: Q4 outlook (`01:36:50`), Dyna/Gemini Robotics 2/Optimus/灵巧手 (`01:19:53`), post-Unitree revenue quality (`01:01:51`), concrete Unitree/AMD figures. Flagged ASR: `[00:47:04]` `astrum` (World Labs *Marble* vs Astra), `VOA`/`Word Action Model`/`Cloud`. |
| 70 | `moonuncle:bili-bv18zn96rexw` | 7 H2, 63 ts, 0 missing | None | `summary.zh-CN.md:40`: `嘉宾主张`→`核心主张`; `:64`: `[00:43:01]`→`[00:38:40]` (guest); `:71, :83`: `[01:49:57]`→`[01:49:20]` (guest) | Optional expansion: title keywords (`睡地板`, `情商`, `生物`, `硅谷`, `百度`). Flagged ASR: `[01:28:35]` `i人/e人` inversion, `[01:39:39]` `骗取他`→`pitch 他`, `元马资本`/`朱小虎`/`奇奇创谈`. |

## Validation

- Ran `uv run --no-sync python scripts/validate.py` and `git diff --check` before committing.
- Zero `reviewed` upgrades; zero edits to `transcript.zh-CN.md` or ASR JSON artifacts.
