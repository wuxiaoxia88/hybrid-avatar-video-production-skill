# Hybrid Avatar Video Production Skill

A provider-aware Codex Skill for classifying, planning, producing, resuming, and auditing short avatar videos. It routes source material into an explanatory-knowledge, opinion, or courier-operations workflow before using a shared guarded production pipeline.

The repository is intentionally a Skill, not a copy of a private production factory. It contains reusable operating rules, sanitized configuration examples, and read-only validators. It does not contain voices, avatars, credentials, provider IDs, private media, account balances, or publishing automation.

## What it helps with

- Vertical avatar-video planning and production
- Automatic content-route recommendation with explicit user confirmation
- Separate explanatory, opinion-led, and courier-operations workflows
- Preview and paid-generation approval gates
- Provider-safe upload, creation, polling, and recovery
- Full-screen presenter plus semantic middle visuals
- Shotcraft shot cards, frozen assets, deterministic timing, and staged quality gates
- Local ASR, captions, BGM ducking, loudness, decode, and manifest checks
- Streamlined delivery with one cover-integrated MP4 and one copy-ready publishing text file

It does **not** authorize paid generation or social-platform publishing by itself.

## Content routing

The Skill does not assume that every source should become a science-pop explainer. It first recommends one of four routes:

| Route | Primary viewer outcome | Style focus |
| --- | --- | --- |
| `explanatory` | Understand a concept, mechanism, or evidence set | Neutral explanation, sourced visuals, definitions and examples |
| `opinion` | Reconsider a judgment or take an argued position | Conflict, thesis, trade-off, recommendation |
| `courier_knowledge` | Make a network or outlet operating decision | Profit, delivery rights, exceptions, customer touchpoints, cash flow and risk |
| `mixed` | Resolve a competing explanation and judgment | Stop and ask the user which outcome is primary |

The route, confidence, reasoning, and selected workflow are shown to the user before script approval. A user may override the recommendation; the override is recorded. Paid generation remains blocked until the route and script are confirmed.

## Install in Codex

After this repository is published:

```bash
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo wuxiaoxia88/hybrid-avatar-video-production-skill \
  --path . \
  --name hybrid-avatar-video-production
```

Then start with a request such as:

```text
Use $hybrid-avatar-video-production to audit my current vertical avatar-video project and propose a production plan before any paid generation.
```

For a source that may be explanatory or opinion-led:

```text
Use $hybrid-avatar-video-production to classify this material, explain the route choice, and wait for my confirmation before drafting or generating anything.
```

## Quick local validation

```bash
python3 scripts/preflight.py --config assets/pipeline.example.json --allow-placeholders --skip-tools
python3 -m unittest discover -s tests -v
```

For a real project, copy the sample configuration, replace all `configure-me` values, and run without `--allow-placeholders` or `--skip-tools`.

## Example production shape

The sample uses a 1080×1920, 25 fps, 45–75 second vertical master. A common hybrid layout keeps the presenter full-screen near the opening and ending, while the middle uses a circular avatar overlay with evidence, relationship, and action visuals. These are starting values, not platform laws.

The visual workflow is staged as: lock the brief and claims → assign one shot card and read hold per substantive shot → freeze assets and record the layout manifest → prove deterministic visual timing → add narration, music, and SFX → assemble captions and safe-area layout → run project and media gates → decode and review the final. The reusable card vocabulary includes `chart-live-moves`, `panel-grid-moves`, `timeline-travel`, `gauge-readout-moves`, and `integration-hub-map`; the default read hold is at least 0.65 seconds.

For diagnosis and prioritization topics, the sample rules support a `problem-inventory-dashboard` visual system: tool/problem contrast, signal cards, problem inventory, priority matrix, and one first action. Numbers, labels, nodes, and edges remain source-bound or explicitly illustrative. Render-time inputs stay frozen and local; live sensitive data, network fetches, browser timers, wall-clock dependencies, and unseeded randomness are disallowed.

See [the Shotcraft production adapter](references/shotcraft-production.md) for the card definitions, asset records, and acceptance details.

The default final handoff is intentionally small: one MP4 with a silent, static 0.60-second approved cover prepended before the synchronized content, plus one UTF-8 text file containing only title, body, and tags. Production masters, independent cover, captions, audio, QC, risk review, state, and manifest remain internal evidence rather than user-facing deliverables.

Paid-provider parameters are always live-run inputs. Credit reserves, billing rules, supported engines, and tool schemas must be checked against the connected account before use.

## Provider references

- [HeyGen avatar-video overview](https://docs.heygen.com/docs/create-videos-with-avatars-archived)
- [MiniMax API overview](https://platform.minimax.io/docs/api-reference/api-overview)
- [MiniMax MCP guide](https://platform.minimax.io/docs/guides/mcp-guide)

Provider documentation can change. The Skill therefore validates current capabilities at runtime instead of treating a historical project setting as universal.

## 中文简介

这是一个可分享的数字人短视频生产 Skill，覆盖内容包、配音、数字人生成、语义画面、字幕、音乐、封面、断点续跑与媒体 QC。默认只生成本地发布包，不自动登录或发布平台；所有付费步骤都需要明确授权。

## License

MIT. See [LICENSE](LICENSE).
