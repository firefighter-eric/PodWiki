# Gemini AI QA Audit — Batch 044 (Episodes 216–220 / 238)

> Scope: independent read-only audit of `README.md`, `summary.zh-CN.md`, and full `transcript.zh-CN.md` (Chinese-only episodes) for episodes 216–220. Workflow statuses remain unchanged (`metadata: verified`, `transcript: machine`, `summary: draft`).

## Summary Table

| # | Episode | Path | Severity | Summary Edits Applied | Key Findings |
| --- | --- | --- | --- | --- | --- |
| 216 | `luoyonghao:009` | `shows/luoyonghao/episodes/009-jia-zhangke` | `MED` | Yes (4 edits) | Fixed `木头鱼上喜宴`→`喜宴上上木头鱼`, fixed Shanxi Writers' Assoc timeline conflation (gap year, not high school), separated `《小山回家》` vs `《小武》` support, filled 30m `主题导航` gap (`[01:35:02]`–`[02:05:31]`). |
| 217 | `zhangxiaojun:117` | `shows/zhangxiaojun/episodes/117-xie-qingchi` | `LOW` | Yes (4 edits) | Updated stale SHA-256 in `编辑记录` (`4e29ad57...`→`e65d5629...`), tightened `[04:03:23]`→`[04:06:42]` and `[01:07:39]`→`[01:07:33]`, clarified 2-year vs 1-year reading phrasing. |
| 218 | `luoyonghao:008` | `shows/luoyonghao/episodes/008-ye-guofu` | `LOW` | Yes (3 edits) | Clarified host/guest attribution on offline browsing, tightened `[01:30:53]`→`[01:30:59]`, added omitted ~4m38s `预制菜` publisher chapter to `主题导航`. |
| 219 | `luoyonghao:007` | `shows/luoyonghao/episodes/007-song-fangjin` | `LOW` | Yes (3 edits) | Distinguished Zhou Fang's `写作秘诀` vs `灵感秘诀` in both body and `5 分钟读完`; tightened `[04:28:03]`→`[04:27:45]` (-18s). |
| 220 | `luoyonghao:006` | `shows/luoyonghao/episodes/006-pan-tianhong` | `LOW` | Yes (2 edits) | Clarified `五年内全球十亿观看/订阅` target; tightened `[01:55:05]`→`[01:55:07]`. |

## Detailed Notes & Human-Review Backlog

### 1. `luoyonghao:009` (`009-jia-zhangke`) — `MED`
- **SHA-256**: Matches `README.md` (`77784e6d...5b1e`).
- **Notable ASR defects**: `贾樟柯`→`贾阳科/蒋科`, `市山尚三`→`市山上山`, `Office Kitano`→`Office Kikano`, `余力为`→`于立卫/余立伟`, `戈达尔`→`葛达尔`, `林洪桐`→`林宏同`, `宁瀛`→`林颖`, `苏童`→`书童`, `《三峡好人》`→`三下好人`, `《血疑》`→`雪姨`, `Mr. OK`→`Miss OK`, `JVC`→`GVC`, `LD`→`LED`.

### 2. `zhangxiaojun:117` (`117-xie-qingchi`) — `LOW`
- **Stale hash**: `summary.zh-CN.md` L105 had pre-correction `4e29ad57...`, updated to `e65d5629...`. `README.md` already matched.
- **Notable ASR defects**: `谢青池`→`谢清池`, `Ilya`→`Elijah/伊俩`, `Quoc Le`→`Kokli/Quan Kelly`, `Jeff Dean`→`Jeffding`, `Yann LeCun`→`杨老坤`, `Andrej Karpathy`→`Andrew Cassidy`, `Richard Sutton`→`有一小沙顿/沙总`, `Jason Wei`→`杰森魏`, `姚顺宇`→`姚坤宇/孙女士` (misgendered), `AlexNet`→`SNet`, `The Bitter Lesson`→`Bit Lesson`, `CUDA`→`扩大/库大`, `Chinchilla`→`强气量`, `LAION-5B`→`Line 五 B`, `Claude`→`Cloud`, `Cursor`→`Keras`, `MFU`→`MSU`, `MoE`→`M E`, `SOTA`→`缩塔/索塔`.

### 3. `luoyonghao:008` (`008-ye-guofu`) — `LOW`
- **SHA-256**: Matches `README.md` (`3ff4b5b4...a596`).
- **Notable ASR defects**: `MINISO Land`→`蜜雪凉/米其林的店`, `TOP TOY/名创优品`→`淘不淘/名淘优品`, `Trader Joe's`→`屈臣氏/缺德旧`, `三鹰美术馆`→`山鹰美术馆`, `锤子科技`→`垂直科技`, `东来哥`→`邓磊哥`, `宝洁`→`保洁`, `商品老大`→`烧饼老大`, `坪效`→`评效`, `自有IP`→`自由IP`.
- **Human review**: `[01:12:07]` high-sensitivity quote; Sam's Club inflection year (`19` vs `2011`).

### 4. `luoyonghao:007` (`007-song-fangjin`) — `LOW`
- **SHA-256**: Matches `README.md` (`f24bd1d4...62e4`).
- **Notable ASR defects**: `邵艺辉`→`邵逸辉`, `邹静之`→`周静之`, `于正`→`余震`, `束焕`→`舒焕`, `迟子建`→`池子健`, `汪曾祺`→`汪宗期`, `项飙`→`向标`, `《钟山》《花城》`→`中山花城`, `《周处除三害》`→`周除除三害`, `FIRST影展`→`负责的影展`, `功能机`→`工农机`, `控评`→`空评`.

### 5. `luoyonghao:006` (`006-pan-tianhong`) — `LOW`
- **SHA-256**: Matches `README.md` (`d6d39af5...db6cd`).
- **Omissions**: MrBeast (`[00:56:25]–[01:01:58]`), iPhone 17 Pro Max unboxing (`[01:06:31]–[01:11:10]`), OPPO/TVC rebate rant (`[01:11:12]–[01:16:53]`), social anxiety/health (`[01:20:04]–[01:27:19]`).
- **Notable ASR defects**: `何同学`→`何东学`, `Tim`→`team老师`, `影视飓风`→`影视剧风`, `星奥传媒`→`新奥传媒`, `锤子科技`→`垂直科技`, `MagSafe`→`Maxif`, `忒修斯之船`→`苏修斯之船`, `百大UP主`→`百搭UP主`.
