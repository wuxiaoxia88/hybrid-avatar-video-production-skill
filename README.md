# Hybrid Avatar Video Production Skill

A provider-aware Codex Skill for planning, producing, resuming, and auditing short avatar videos. It combines a rendered presenter with local semantic visuals, narration, captions, music, covers, manifests, and evidence-backed media quality control.

The repository is intentionally a Skill, not a copy of a private production factory. It contains reusable operating rules, sanitized configuration examples, and read-only validators. It does not contain voices, avatars, credentials, provider IDs, private media, account balances, or publishing automation.

## What it helps with

- Vertical avatar-video planning and production
- Preview and paid-generation approval gates
- Provider-safe upload, creation, polling, and recovery
- Full-screen presenter plus semantic middle visuals
- Local ASR, captions, BGM ducking, loudness, decode, and manifest checks
- Manual publishing packages for multiple platforms

It does **not** authorize paid generation or social-platform publishing by itself.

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

## Quick local validation

```bash
python3 scripts/preflight.py --config assets/pipeline.example.json --allow-placeholders --skip-tools
python3 -m unittest discover -s tests -v
```

For a real project, copy the sample configuration, replace all `configure-me` values, and run without `--allow-placeholders` or `--skip-tools`.

## Example production shape

The sample uses a 1080×1920, 25 fps, 45–75 second vertical master. A common hybrid layout keeps the presenter full-screen near the opening and ending, while the middle uses a circular avatar overlay with evidence, relationship, and action visuals. These are starting values, not platform laws.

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
