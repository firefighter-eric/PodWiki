# Gemini AI QA Audit — Batch 048 (Episodes 236–238 / 238 — FINAL BATCH)

> Scope: independent read-only audit of `README.md`, `summary.zh-CN.md`, and full `transcript.zh-CN.md` (Chinese-only episodes) for episodes 236–238. Workflow statuses remain unchanged (`metadata: verified`, `transcript: machine`, `summary: draft`).

## Summary Table

| # | Episode | Path | Severity | Summary Edits Applied | Key Findings |
| --- | --- | --- | --- | --- | --- |
| 236 | `zhangxiaojun:98` | `shows/zhangxiaojun/episodes/98-chen-jianyu` | `MED` | Yes (5 edits) | Updated stale SHA-256 in `编辑记录` (`a93a899e...`→`259954ed...`); cleaned line 3 disclaimer wording; tightened 3 `主题导航` anchors (`Octo`, `PaLM-E`, `HiRT`). |
| 237 | `zhangxiaojun:94` | `shows/zhangxiaojun/episodes/94-song-lin` | `MED` | Yes (3 edits) | Updated stale SHA-256 in `编辑记录` (`a88504fb...`→`f7200c71...`); fixed `公司估值`→`公司股价`; replaced `[01:02:30]`→`[01:10:09]` for differentiable compression branch. |
| 238 | `zhangxiaojun:91` | `shows/zhangxiaojun/episodes/91-he-junxian` | `LOW` | Yes (5 edits) | Updated stale SHA-256 in `编辑记录` (`010010f5...`→`90eb308f...`); cleaned line 3 disclaimer wording; aligned `[01:03:38]`→`[01:02:55]` and `[02:16:49]`→`[02:16:18]`; updated `张小珺` line 1242 note. |

## Detailed Notes & Human-Review Backlog

### 1. `zhangxiaojun:98` (`98-chen-jianyu`) — `MED`
- **Stale hash**: Updated `summary.zh-CN.md` L148 (`a93a899e...`→`259954ed...`). `README.md` already matched.
- **Omissions**: `02:09:22–02:21:41` (~12m, Chen Jianyu's Tsinghua/Berkeley/MPC/Waymo offer/founding background; only in `主题导航`).
- **Notable ASR defects**: `星动纪元`→`心动纪元`, `具身`→`巨深/巨生`, `VLM/VLA/LLM`→`V O M/V O A/A I M`, `SayCan`→`See看/C can`, `Sergey Levine`→`Sergey Ivan`, `Chelsea Finn`→`Chase`, `Octo`→`acton`, `PaLM-E`→`POM/Palmi`, `HiRT`→`Hierarchical Robert Transformer`, `Waymo`→`VM`, `ALOHA`→`你好`, `scaling law`→`scaling落`.

### 2. `zhangxiaojun:94` (`94-song-lin`) — `MED`
- **Stale hash**: Updated `summary.zh-CN.md` L143 (`a88504fb...`→`f7200c71...`). `README.md` already matched.
- **Omissions**: `[02:03:44]–[02:09:43]` (Mamba-2/SSD/GLA & Flash Linear Attention), `[02:16:24]–[02:26:19]` (MiniMax-01 infra, hybrid lineage, 10–20% attention ratio).
- **Notable ASR defects**: `linear attention`→`力量 tension/neural attention/NVIDIA attention`, `NSA`→`NIS/nsc/Latent Sparse Attention`, `DeepSeek`→`DBC/dbsc`, `MoBA`→`M O M A/mobile`, `Tri Dao/Albert Gu`→`渠道和 Albert Ma`, `Mamba-2`→`member two`, `The Bitter Lesson`→`the better lesson`.

### 3. `zhangxiaojun:91` (`91-he-junxian`) — `LOW`
- **Stale hash**: Updated `summary.zh-CN.md` L138 (`010010f5...`→`90eb308f...`). `README.md` already matched.
- **Notable ASR defects**: Line 1097 `它的 loss 也是一直在涨` (likely *response length* or AIME score, verify audio); line 792 `三十B` (verify vs `37B`); `14.8T`→`十四点八千亿量`, `2.788M H800`→`二点七八八兆H八百`, `Math Shepherd`→`Maths Sheffer/Mass Shaffer`, `GSM8K`→`Jason 八 k`, `Lean`→`Ling`, `Ilya/NeurIPS`→`伊利啊/New Rips`.
