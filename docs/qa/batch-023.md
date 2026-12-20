# QA Batch 023 Report (Episodes 111–115 / 238)

- **Reviewer**: Independent Gemini AI QA (5 parallel read-only subagents + main agent verification)
- **Scope**: 5 Chinese episodes (`sv101`, `latetalk`, `luoyonghao`, `zhangxiaojun`)
- **Workflow Status**: Preserved (`metadata: verified`, `summary: draft`, `transcript: machine` — zero premature `reviewed` upgrades)

## Summary of Audited Episodes

| # | Episode ID | Structural | Reader Leaks | Edits Applied | Remaining Notes / Human Review |
| --- | --- | --- | --- | --- | --- |
| 111 | `sv101:247` | 7 H2, 79 ts, 0 missing | None | `summary.zh-CN.md:35`: added 2022 Google code-gen maturity caveat; `:58`: `[00:55:17]`→`[00:55:31]`; `:89`: added xAI 10-month / 1-year cliff departure context | All hashes match. Optional: DeepSeek V4 Day Zero/Miles, RadixArk mission, AI pause argument, 《甄嬛传》. Flagged ASR: `SGLane`/`S上`→`SGLang`, `Redex Arc`/`Red Shark`→`RadixArk`, `P shit大`→`pitch deck`. Sensitive guest remark (`这个剪掉`) remains at `[00:49:34]`. |
| 112 | `latetalk:176` | 7 H2, 83 ts, 0 missing | None | `summary.zh-CN.md:29`: sharpened Yao's non-typical tech-oriented framing; `:44`: `腾讯新闻在站内接入元宝入口`; `:74`: `[01:17:51]`→`[01:17:52]`; `:88`: `办公 Agent 和元宝（Chatbot）`; `:94`: `[01:21:38]`→`[01:21:29]` | All hashes match. Optional: 5.5-min ByteDance/Tencent/Alibaba/Kimi/DeepSeek competitive segment (`[01:21:38]`–`[01:27:12]`). Flagged ASR: `Sarpike`, `VLM`→`WeLM`, `鸡模`→`基模`, `D T T`→`第一梯队`. |
| 113 | `sv101:246` | 7 H2, 128 ts (66 unique), 0 missing | None | `summary.zh-CN.md:13`: `北京时间七月二十八日上午` & `[00:38:24]`; `:22`: `[01:04:15]`→`[01:05:04]` | **Stale `refined.json` SHA-256** in `README.md:156` (`07e9c78a...` vs actual `62e31601...`, defer to dedicated hash-audit PR). Optional: open-weight letter, Thinking Machines Lab/`Tinker`, Anthropic Feb distillation claims. |
| 114 | `luoyonghao:035` | 7 H2, 174 ts, 0 missing | None | `summary.zh-CN.md:65, :107`: fixed `领跑国际`→`零跑国际` (2×); `:45, :120, :130`: `[01:47:00]`→`[01:46:55]` (D99 quote) | All hashes match. Optional: Dahua set-top box spin-off/Motorola, 2020 Hefei rescue, 10-year lock-up commitment (`不减值`→`不减持`). |
| 115 | `zhangxiaojun:xiaoyuzhou-6a69b07eb581962ce2bd4d97` | 7 H2, 105 ts, 0 missing | None | `summary.zh-CN.md:66`: fixed ASR typo `地谷`→`第谷` (Tycho Brahe) | **Stale `refined.json` SHA-256** in `README.md:225` (`9a080c77...` vs actual `a6e7351d...`). Optional: `Max Tegmark`, Recursive/RSI (`田渊栋`), `Vibe Training`, Anthropic SAE/transcoder. Flagged ASR: `百亿` vs `万亿` (`智谱`) discrepancy. |

## Validation

- Ran `uv run --no-sync python scripts/validate.py` and `git diff --check` before committing.
- Zero `reviewed` upgrades; zero edits to `transcript.zh-CN.md` or ASR JSON artifacts.
