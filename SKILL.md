---
name: hybrid-avatar-video-production
description: Classify source material as explanatory knowledge, opinion, or courier-operations knowledge, get route confirmation, then plan, produce, resume, or audit guarded avatar videos with local QC and streamlined delivery; not for automatic publishing.
---

# Hybrid knowledge and opinion video production

Build a reviewable video package while separating content-route decisions, free local work, paid provider actions, and publishing.

## Route the material before production

Do not apply the default explanatory-video style to every source. First inventory the material and infer the viewer outcome:

1. Read the actual source, project state, and existing locks or provider jobs. Do not classify from a filename or a few keywords alone.
2. Recommend exactly one route: `explanatory`, `opinion`, `courier_knowledge`, or `mixed`.
3. Show the route, confidence, evidence for the decision, the workflow that would be loaded, and the main style differences.
4. Stop at `awaiting_route_confirmation`. The user may accept the recommendation, choose another route, or ask for a mixed treatment.
5. Persist the confirmed route and any override reason before script work. A route recommendation is not permission for paid generation.

Read [references/content-routing.md](references/content-routing.md) for the rubric and confirmation contract. Then read only the selected route reference:

- `explanatory`: [references/explanatory-workflow.md](references/explanatory-workflow.md), for science-pop and concept-explanation videos.
- `opinion`: [references/opinion-courier-workflow.md](references/opinion-courier-workflow.md), for thesis-led commentary and judgment videos.
- `courier_knowledge`: [references/opinion-courier-workflow.md](references/opinion-courier-workflow.md), using its network-owner operating lens.
- `mixed`: keep the paid gate closed until the user chooses which viewer outcome is primary.

Record route metadata in the content package:

```json
{
  "contentRoute": "courier_knowledge",
  "routeConfidence": "high",
  "routeReason": "The material asks the viewer to make an operating decision, not only understand a concept.",
  "confirmationStatus": "awaiting_user",
  "overrideReason": null
}
```

## Establish scope before acting

1. Locate the user's real project root, configuration, current run state, and existing provider IDs. Do not assume the current directory is the production root.
2. Confirm the target platform, aspect ratio, duration, language, identity assets, approved voice, and whether the user has authorized paid generation.
3. Treat voice IDs, avatar IDs, credit balances, paths, and provider capabilities as run-specific configuration. Never copy account-specific values from examples.
4. If the user asked for a plan or preview first, stop at that review gate. Approval to draft does not authorize paid generation or publishing.

Read [references/workflow.md](references/workflow.md) when creating or running a production. Read [references/configuration.md](references/configuration.md) when adapting parameters or validating a project.

Apply [references/shotcraft-production.md](references/shotcraft-production.md) to the shot plan and production order. It adds reusable shot cards, frozen-asset records, deterministic timing, and explicit visual/media gates without replacing the selected provider, renderer, frame rate, canvas, or delivery contract.

## Shared production contract

1. Create an immutable source snapshot and a content package containing the confirmed route, one core claim, evidence, narration, visual plan, cover copy, and one universal publishing copy.
2. Complete the route, script, risk, and all free local gates before paid work: configuration preflight, narration duration, local ASR, critical-term checks, visual collision checks, and quota estimation.
3. For a new identity, look, or voice, create only the smallest approved preview and obtain human acceptance before a full paid render.
4. Immediately persist every returned asset or video ID with its input hash and approval reference. If an ID exists, poll or download that exact job; never recreate it merely because a poll timed out.
5. Finish the authoritative content video locally with route-appropriate semantic visuals, captions, music ducking, loudness control, cover, manifest, and publishing copy. Then prepend the approved cover as a silent, unchanged 0.60-second clip. Shift the complete content video, narration, and burned captions together by 0.60 seconds, and force a keyframe at 0.
6. Require final ASR, full decode, audio, visual, manifest, and test evidence before marking a job complete. Advance batch cursors only when the entire selected batch meets its completion rule.
7. By default, deliver only two user-facing files: the cover-integrated MP4 and a plain-text publishing-copy file containing only title, body, and tags. Keep masters, independent cover, audio, captions, music, QC, risk review, state, and manifest internally for traceability. Do not log in to or publish on a social platform unless the user gives separate, explicit authorization.

Read [references/content-and-research.md](references/content-and-research.md) for content claims, [references/delivery.md](references/delivery.md) for the final two-file contract, [references/heygen-oauth-mcp.md](references/heygen-oauth-mcp.md) when HeyGen OAuth/MCP is selected, [references/media-qc.md](references/media-qc.md) for final acceptance, and [references/recovery-and-idempotency.md](references/recovery-and-idempotency.md) for failed or interrupted runs.

For diagnosis or prioritization videos, use the `problem-inventory-dashboard` visual system when it fits the confirmed viewer outcome. Keep its beats, source binding, and single-action ending explicit in the content package; do not replace the middle with an ungrounded generic graph.

## Non-negotiable safety rules

- Never expose or persist API keys, OAuth tokens, authorization headers, presigned upload URLs, temporary download URLs, provider emails, or private media.
- Never silently change providers or billing paths to bypass failed authentication, missing capability, insufficient balance, or a closed paid gate.
- Never report a paid render as created or complete without a persisted provider ID and a terminal provider status.
- Never treat an automatic route recommendation as user approval. Keep paid generation closed while the route or script is awaiting confirmation.
- Never fabricate first-person experience or present an unverified claim as fact.
- Never use a sample credit reserve, model, voice, avatar, schedule, or path as if it were the user's live value.

## Deterministic checks

Copy [assets/pipeline.example.json](assets/pipeline.example.json) into the user's project and replace every `configure-me` value. Run:

```bash
python3 scripts/preflight.py --config /absolute/path/to/pipeline.json
python3 scripts/media_qc.py --config /absolute/path/to/pipeline.json --cover /absolute/path/to/cover.png /absolute/path/to/final.mp4
```

These scripts are local and read-only. They do not authenticate, upload, generate, spend credits, or publish.

## Completion report

For a successful final handoff, show the cover-integrated video and the copy-ready publishing text without adding a publication-status field. Report operational status, provider IDs, paid usage, failed stages, or QC details only when the job is incomplete, the user asks, or the information requires attention. Separate confirmed evidence from assumptions or provider information that may have changed.
