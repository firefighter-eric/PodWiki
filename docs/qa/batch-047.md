# Gemini AI QA Audit — Batch 047 (Episodes 231–235 / 238)

> Scope: independent read-only audit of `README.md`, `summary.zh-CN.md`, and full `transcript.zh-CN.md` (Chinese-only episodes) for episodes 231–235. Workflow statuses remain unchanged (`metadata: verified`, `transcript: machine`, `summary: draft`).

## Summary Table

| # | Episode | Path | Severity | Summary Edits Applied | Key Findings |
| --- | --- | --- | --- | --- | --- |
| 231 | `zhangxiaojun:103` | `shows/zhangxiaojun/episodes/103-chen-mian` | `LOW` | Yes (1 edit) | Updated 3 stale SHA-256 hashes in `编辑记录` (`aligned`, `refined`, `transcript`). |
| 232 | `whynottv:001` | `shows/whynottv/episodes/001-yang-shuo` | `LOW` | Yes (2 edits) | Added closing ~4m17s reversal segment to `主题导航`; expanded `编辑记录` ASR/negation checklist. |
| 233 | `zhangxiaojun:106` | `shows/zhangxiaojun/episodes/106-wang-he` | `LOW` | Yes (3 edits) | Refined `1% 甚至更小` & deformable tasks nuance; updated 3 stale SHA-256 hashes in `编辑记录`. |
| 234 | `zhangxiaojun:101` | `shows/zhangxiaojun/episodes/101-ming-chaoping` | `MED` | Yes (2 edits) | Cleaned line 3 disclaimer wording; updated 3 stale SHA-256 hashes in `编辑记录`. |
| 235 | `zhangxiaojun:99` | `shows/zhangxiaojun/episodes/99-yang-zhao` | `MED` | Yes (3 edits) | Tightened `[01:07:29]`→`[01:07:31]`; added 3 `主题导航` entries covering prior startup, 150-person org, and CEO feedback style. |

## Detailed Notes & Human-Review Backlog

### 1. `zhangxiaojun:103` (`103-chen-mian`) — `LOW`
- **Stale hashes**: Updated `summary.zh-CN.md` L195 (`aligned`, `refined`, `transcript`). `README.md` already matched (`f70df61e...`).
- **Notable ASR defects**: `Lovart`→`Lavart/Lavert/拉瓦尔`, `Manus`→`Minus/Manas`, `YouWare`→`Uwell/U V`, `Claude 3.5`→`Corel 三点五`, `Hillhouse`→`Heal House`, `字节`→`自己`, `四万美金` (T465, likely `四百万美金`).

### 2. `whynottv:001` (`001-yang-shuo`) — `LOW`
- **SHA-256**: Matches `README.md` (`8c065c49...6a81`).
- **Notable ASR defects**: `WhynotTV`→`Yonder TV`, `Kalman Filter`→`Camera Filter`, `Elon`→`伊朗/一龙`, `宇树`→`雨树`, `逐际动力`→`逐基动力`, `遥操作`→`摇操作`, `具身智能`→`巨神智能`; negation slips at `[00:45:02]` and `[01:20:46]`.

### 3. `zhangxiaojun:106` (`106-wang-he`) — `LOW`
- **Stale hashes**: Updated `summary.zh-CN.md` L195 (`aligned`, `refined`, `transcript`). `README.md` already matched (`4db27c7c...`).
- **Notable ASR defects**: `王鹤`→`王贺`, `Leonidas Guibas`→`利诱/六`, `Skild AI`→`skilled/Skill的AI`, `PaLM-E`→`POME`, `宇树`→`语数`, `遥操`→`要操/腰操`, `具身`→`巨神/巨深`, `6D pose`→`sixty pose`.

### 4. `zhangxiaojun:101` (`101-ming-chaoping`) — `MED`
- **Stale hashes**: Updated `summary.zh-CN.md` L192 (`aligned`, `refined`, `transcript`). `README.md` already matched (`bba15152...`).
- **Notable ASR defects**: `ByteDance`→`Binance字节跳动`, `Windsurf`→`Winthrop`, `Anthropic`→`Ethopic`, `a16z`→`H六Z`, `DeepSeek`→`DiveC`, `YouWare`→`U Wear/You Will`, `vibe coder`→`web coder`, `The Bitter Lesson`→`the beta less`.

### 5. `zhangxiaojun:99` (`99-yang-zhao`) — `MED`
- **SHA-256**: Matches `README.md` (`791e0aea...36b`).
- **Notable ASR defects**: `杨钊`→`杨昭`, `能量奇点`→`能量起点`, `洪荒`→`红方/红黄/红荒`, `经天`→`今天/惊天`, `ITER`→`Eter`, `SPARC`→`Spark`, `FRC`→`长反卫星`, `五万千瓦` (`[01:20:18]`, 10× slip vs `五百兆瓦` at `[01:39:20]`).
