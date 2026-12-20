# Gemini AI QA Audit — Batch 042 (Episodes 206–210 / 238)

> Scope: independent read-only audit of `README.md`, `summary.zh-CN.md`, and full `transcript.zh-CN.md` (Chinese-only episodes) for episodes 206–210. Workflow statuses remain unchanged (`metadata: verified`, `transcript: machine`, `summary: draft`).

## Summary Table

| # | Episode | Path | Severity | Summary Edits Applied | Key Findings |
| --- | --- | --- | --- | --- | --- |
| 206 | `zhangxiaojun:128` | `shows/zhangxiaojun/episodes/128-ji-yichao` | `MED` | Yes (3 edits) | Fixed priority-order inversion `API、MCP、浏览器`→`MCP、API、浏览器`; fixed 101s `主题导航` shift `[02:30:29]`→`[02:32:10]`; added 5 major omitted `主题导航` segments. |
| 207 | `yiqitietalk:1` | `shows/yiqitietalk/episodes/1-sun-ruiyi-wu-xiangdong` | `LOW` | Yes (2 edits) | Filled ~4m29s omission (`[00:25:22]–[00:29:51]`) in `5 分钟读完` and `主题导航`. |
| 208 | `luoyonghao:015` | `shows/luoyonghao/episodes/015-liu-jingkang` | `MED` | Yes (5 edits) | Updated stale `aligned.json.gz` & `refined.json` SHA-256 hashes in `编辑记录`; added 5 omitted major `主题导航` segments (Meta/Vision Pro, AR glasses, GoPro 337, STAR Market IPO, culture). |
| 209 | `luoyonghao:014` | `shows/luoyonghao/episodes/014-da-peng` | `LOW` | Yes (2 edits) | Clarified `陈小敏` cameo nuance; added 5 omitted major `主题导航` entries. |
| 210 | `luoyonghao:013` | `shows/luoyonghao/episodes/013-yan-junjie` | `LOW` | Yes (5 edits) | Fixed overseas headcount scope (`整个海外团队只有二三十人`), fixed 1m49s `主题导航` shift `[01:18:13]`→`[01:20:02]`, added 3 `主题导航` entries, logged `Talki`→`Talkie` note. |

## Detailed Notes & Human-Review Backlog

### 1. `zhangxiaojun:128` (`128-ji-yichao`) — `MED`
- **SHA-256**: Matches `README.md` (`df96a574...51a`). `refined.json` not tracked in `README.md`.
- **Notable ASR defects**: `Manus`→`Minus`/`Manas`/`Mantis`/`Midas`, `季逸超/Peak`→`季一超/Pic`, `肖弘`→`萧红/小红`, `杨立昆/田渊栋`→`杨乐坤/田云栋`, `DeepMind/Demis`→`地脉/Davis`, `Anthropic`→`Fargate`, `Andrej Karpathy`→`Andrew Capacity`, `Claude`→`Cloud`, `token`→`偷控`, `vibe ARR`→`外部ARR`, `The Bitter Lesson`→`Better Lesson`, `SWE-bench`→`sweep benchmark`, `Maggie` (verify vs `Magi`).
- **Fact-check**: Guest claimed GPT-3 early access in 2019 (`[00:20:39]`, historically 2020); verify ARR figures ($12M/$100M), RLI 2.5%, SOC 2/ISO/GDPR claims.

### 2. `yiqitietalk:1` (`1-sun-ruiyi-wu-xiangdong`) — `LOW`
- **SHA-256**: Matches `README.md` (`07bb2d90...ad4f`). `refined.json` not pinned in `README.md`.
- **Notable ASR defects**: `孙瑞一`→`Sirui一`, `蒙牛`→`某牛`, `厦马`→`夏马`, `易居`→`一局跑/一居`, `元大都`→`袁大都`, `呈贡`→`成功`, `播客`→`博客`, `法特莱克跑`→`法德拉克跑`, `半马`→`百米` (`[00:20:59]`), `旁观者/跑者`→`胖子的角度` (`[00:22:49]`), `爹味`→`叠位`.

### 3. `luoyonghao:015` (`015-liu-jingkang`) — `MED`
- **Lineage hashes**: `summary.zh-CN.md` line 145 had stale `aligned.json.gz` (`f9fdce22...` vs actual `d9668e4d...`) and `refined.json` (`6f40adaf...` vs actual `d332df75...`). Updated in place. `transcript.zh-CN.md` and `raw.json` match.
- **Omissions**: GoPro 337 investigation (`[02:42:47]–[02:52:10]`), Meta/Vision Pro (`[01:51:02]–[02:00:10]`), AR glasses (`[02:00:12]–[02:07:17]`), STAR Market IPO (`[03:22:13]–[03:27:49]`), culture (`[03:52:12]–[04:00:22]`).
- **Notable ASR defects**: `[02:45:49]`/`[02:46:17]` `仲裁`→`终裁` (ITC context), `[01:19:24]` `十位数` (verify high-impact figure), `GooFace`→GOOVIS, `专六流氓`→专利流氓, `全息相机`→全景相机, `记梦`→即梦, `斯美格鲁泰`→司美格鲁肽, `长坡后选`→长坡厚雪.

### 4. `luoyonghao:014` (`014-da-peng`) — `LOW`
- **SHA-256**: Matches `README.md` (`a8cf20d1...c7c3`). `refined.json` not pinned in `README.md`.
- **Notable ASR defects**: `张朝阳`→`张春阳`, `闫晓楠`→`闫小楠`, `宋方金`→`宋芳晶/宋王金`, `陈砺志`→`陈立志`, `库布里克`→`奥库布里克`, `锤子科技`→`垂直科技`, `《长安的荔枝》`→`《山楂的荔枝》`, `《热烈》`→`《热恋/热列》`, `[05:00:41]` `张伟张伟丽` + `六项提名` (already flagged).

### 5. `luoyonghao:013` (`013-yan-junjie`) — `LOW`
- **SHA-256**: Matches `README.md` (`23caa354...c2e`). `refined.json` not pinned in `README.md`.
- **Notable ASR defects**: `Talkie`→`Talki` (note: kept `Talkie` in Edit 1, see follow-up), `梁文锋`→`梁峰` (L2543), `Andrew Ng`→`Android In`, `Hinton`→`新腾`, `Anthropic`→`Amazon Pick`/`InsurPay`, `Scaling Law`→`Skin Law`, `GPT-5`→`GDP五`, `ChatGPT`→`下GP`, `具身智能`→`巨神智能`, unverified alias `三二二`/`三六二` (context suggests Sora 2).
- **Fact-check**: TR L763 `GPT-3` paper said 2019 (actually May 2020); TR L2405 Ted Chiang described as Taiwan-born (born in the US).
