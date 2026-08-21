---
name: hybrid-avatar-video-production
description: Plan, produce, resume, or audit short avatar videos that combine provider-rendered presenters with local semantic visuals, narration, captions, music, and evidence-backed media QC. Use for guarded, resumable production; not for automatic social publishing.
---

# Hybrid avatar video production

Build a reviewable video package while separating free local work from paid or externally mutating provider actions.

## Establish scope before acting

1. Locate the user's real project root, configuration, current run state, and existing provider IDs. Do not assume the current directory is the production root.
2. Confirm the target platform, aspect ratio, duration, language, identity assets, approved voice, and whether the user has authorized paid generation.
3. Treat voice IDs, avatar IDs, credit balances, paths, and provider capabilities as run-specific configuration. Never copy account-specific values from examples.
4. If the user asked for a plan or preview first, stop at that review gate. Approval to draft does not authorize paid generation or publishing.

Read [references/workflow.md](references/workflow.md) when creating or running a production. Read [references/configuration.md](references/configuration.md) when adapting parameters or validating a project.

## Production contract

1. Create an immutable source snapshot and a content package containing one core claim, evidence, narration, visual plan, cover copy, and platform copy.
2. Complete all free gates before paid work: configuration preflight, narration duration, local ASR, critical-term checks, visual collision checks, and quota estimation.
3. For a new identity, look, or voice, create only the smallest approved preview and obtain human acceptance before a full paid render.
4. Immediately persist every returned asset or video ID with its input hash and approval reference. If an ID exists, poll or download that exact job; never recreate it merely because a poll timed out.
5. Finish locally with semantic visuals, captions, music ducking, loudness control, covers, manifest, and platform packages.
6. Require final ASR, full decode, audio, visual, manifest, and test evidence before marking a job complete. Advance batch cursors only when the entire selected batch meets its completion rule.
7. Deliver local files for human viewing. Do not log in to or publish on a social platform unless the user gives separate, explicit authorization.

Read [references/content-and-research.md](references/content-and-research.md) for content claims, [references/heygen-oauth-mcp.md](references/heygen-oauth-mcp.md) when HeyGen OAuth/MCP is selected, [references/media-qc.md](references/media-qc.md) for final acceptance, and [references/recovery-and-idempotency.md](references/recovery-and-idempotency.md) for failed or interrupted runs.

## Non-negotiable safety rules

- Never expose or persist API keys, OAuth tokens, authorization headers, presigned upload URLs, temporary download URLs, provider emails, or private media.
- Never silently change providers or billing paths to bypass failed authentication, missing capability, insufficient balance, or a closed paid gate.
- Never report a paid render as created or complete without a persisted provider ID and a terminal provider status.
- Never fabricate first-person experience or present an unverified claim as fact.
- Never use a sample credit reserve, model, voice, avatar, schedule, or path as if it were the user's live value.

## Deterministic checks

Copy [assets/pipeline.example.json](assets/pipeline.example.json) into the user's project and replace every `configure-me` value. Run:

```bash
python3 scripts/preflight.py --config /absolute/path/to/pipeline.json
python3 scripts/media_qc.py --config /absolute/path/to/pipeline.json /absolute/path/to/final.mp4
```

These scripts are local and read-only. They do not authenticate, upload, generate, spend credits, or publish.

## Completion report

Report the job or series name, status, workflow version, final paths, duration, provider ID, paid usage when available, failed stage, QC results, and remaining human actions. Separate confirmed evidence from assumptions or provider information that may have changed.
