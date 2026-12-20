# Gemini AI QA Audit — Batch 043 (Episodes 211–215 / 238)

> Scope: independent read-only audit of `README.md`, `summary.zh-CN.md`, and full `transcript.zh-CN.md` (Chinese-only episodes) for episodes 211–215. Workflow statuses remain unchanged (`metadata: verified`, `transcript: machine`, `summary: draft`).

## Summary Table

| # | Episode | Path | Severity | Summary Edits Applied | Key Findings |
| --- | --- | --- | --- | --- | --- |
| 211 | `zhangxiaojun:122` | `shows/zhangxiaojun/episodes/122-zhu-xiaohu` | `LOW` | Yes (4 edits) | Removed unsupported `参数`, refined Ilya/LeCun attribution, tightened `[00:20:20]`→`[00:20:26]`, expanded `编辑记录` ASR checklist. |
| 212 | `luoyonghao:012` | `shows/luoyonghao/episodes/012-bi-gan` | `HIGH` | Yes (5 edits) | Fixed 3× `外婆`→`奶奶` (and badminton scene double error: movie clip, not personal memory); fixed 12m `主题导航` shift `[02:59:21]`→`[03:11:30]`; updated stale `aligned.json.gz` & `refined.json` SHA-256 hashes. |
| 213 | `luoyonghao:011` | `shows/luoyonghao/episodes/011-he-tongxue` | `MED` | Yes (8 edits) | Fixed `五年前`→`六年前`, overseas cold-start & coach metaphor attribution, 2 `主题导航` shifts (`[00:13:31]`→`[00:13:11]`, `[00:44:12]`→`[00:42:27]`), stale SHA-256 chain in `编辑记录`, line 3 disclaimer wording. |
| 214 | `luoyonghao:bili-bv1dqkzbhez3` | `shows/luoyonghao/episodes/bili-bv1dqkzbhez3-liu-qian` | `MED` | Yes (7 edits) | Fixed `借钱`→`存钱`, replaced ungrounded `替身`→`托儿`/`影像编辑` (3 places), tightened `[03:18:47]`→`[03:18:51]`, filled 16.5m `主题导航` gap (`[04:03:18]`–`[04:14:17]`), updated stale `aligned.json.gz` & `refined.json` SHA-256 hashes. |
| 215 | `zhangxiaojun:118` | `shows/zhangxiaojun/episodes/118-li-xiang` | `MED` | Yes (3 edits) | Updated 3 stale SHA-256 hashes in `编辑记录`, filled 15m `主题导航` gap (`[01:52:43]`–`[02:07:42]`), aligned VLA narrative order. |

## Detailed Notes & Human-Review Backlog

### 1. `zhangxiaojun:122` (`122-zhu-xiaohu`) — `LOW`
- **SHA-256**: Matches `README.md` (`8b70b55a...443`).
- **Notable ASR defects**: `字节`→`自己`, `Token`→`脱口秀`, `Qwen/千问`→`千万`, `Inference`→`Influence`, `Cursor`→`科色`, `Manus`→`Minus/Minor`, `Lovart`→`Lavat/拉法`, `Sora`→`搜了`, `金沙江创投`→`金山将`, `AVCJ`→`A VC节`, `PLA` / `Airbnb做问诊` / `Apollo` (verify audio).

### 2. `luoyonghao:012` (`012-bi-gan`) — `HIGH`
- **Factual fix**: Bi Gan was raised by his `奶奶`, not `外婆` (29 hits vs 1 cousin reference). The badminton scene at `[01:48:35]–[01:49:04]` was a movie clip about a boy's grandmother, not Bi Gan's personal memory.
- **Lineage hashes**: `summary.zh-CN.md` L131 had stale `aligned.json.gz` (`d1a8eec0...`) and `refined.json` (`349879f2...`). Updated in place.
- **Omissions**: `[00:30:28]–[00:38:39]` (childhood cinema), `[01:08:24]–[01:18:58]` (Chen Yongzhong), `[01:18:58]–[01:23:58]` (pre-film detours), `[02:36:39]–[02:45:38]` (*Resurrection* genesis).
- **Notable ASR defects**: `陈晓卿`→`陈小青`, `李睿珺`→`李瑞军`, `刁亦男`→`刁一南`, `伍佰`→`五百`, `仁科`→`任科`, `李庚希`→`根西`, `比诺什`→`比诺史`, `塔可夫斯基`→`塔古斯基`, `张子健` (likely `张志坚`).

### 3. `luoyonghao:011` (`011-he-tongxue`) — `MED`
- **Lineage hashes**: `summary.zh-CN.md` L115–116 had stale `aligned.json.gz` (`993f06de...`), `refined.json` (`af69e202...`), and `transcript` (`f672bf71...`). Updated in place. `README.md` already matched (`5ad85f68...`).
- **Omissions**: `[00:25:42]–[00:33:19]` (~7.5m, TNT/Smartisan sale), `[01:51:52]–[02:04:59]` (~13m, returning staff, YunOS, Yu Jun, Pixar).
- **Notable ASR defects**: `大疆`→`大江`, `John Lasseter`→`John Laister`, `TNT`→`天梯`, `515 鸟巢`→`五幺五鸟烧`, `Smartisan`→`地震`, `拓竹`→`兔竹`, `Cydia`→`Celia`, `俞军`→`于军`, `公厕`→`公测`.

### 4. `luoyonghao:bili-bv1dqkzbhez3` (`bili-bv1dqkzbhez3-liu-qian`) — `MED`
- **Factual fixes**: `借钱`→`存钱` (`[00:20:13]`); `替身` (0 hits)→`托儿`/`影像编辑` (`[03:52:13]`).
- **Lineage hashes**: `summary.zh-CN.md` L217 had stale `aligned.json.gz` (`540c4942...`) and `refined.json` (`fcdb803c...`). Updated in place.
- **Notable ASR defects**: `Penn & Teller`→`Penn Taylor`/`Pan Taylor`, `Doug Henning`→`Doc Henning`, `Michael Weber`→`Michael微博`, `Ricky Jay`→`Ricky J`, `Michael Ammar`→`Michael阿玛`, `魔壶/白瓶`→`模糊/白屏`, `托儿`→`拖`, `DeepSeek`→`deep sick`, `罗翔说刑法`→`罗翔说法`, `百大 UP 主`→`by up住了`.

### 5. `zhangxiaojun:118` (`118-li-xiang`) — `MED`
- **Lineage hashes**: `summary.zh-CN.md` L206 had stale `aligned.json.gz` (`e6be573c...`), `refined.json` (`54bbf2b8...`), and `transcript` (`63d8d764...`). Updated in place. `README.md` already matched (`dcfb4b26...`).
- **HIGH-priority negation slips for human listening**:
  - `[00:00:36]` & `[01:49:15]`: `当这些能量没消失的时候……其实就是内耗` (likely extra `没`).
  - `[01:50:12]`: `每次遇到这些问题，我们都不会变得更强` (likely extra `不`).
  - `[02:16:31]`: `无论家里还是工作，还是没有内斗` (verify audio).
- **Notable ASR defects**: `一千万 clips`→`一千万颗粒不死`, `L4`→`R4`, `INT4`→`Infini4`, `Thor-U`→`Soar U`, `RL/RLHF`→`I L/RHF`, `Manus`→`Miners/Manders`, `Genspark`→`Jasper/Jenspa`, `梁文锋`→`梁万锋`, `汽车之家`→`七十家/七十二`, `秦致/樊铮/谢炎/谢维国`→`秦志/樊征/谢岩/谢伟国`.
