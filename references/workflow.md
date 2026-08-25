# Workflow and state model

Use this reference when planning a new production, continuing a prior run, or deciding whether a job is complete.

## Recommended state sequence

```text
intake
  -> route_suggested
  -> awaiting_route_confirmation
  -> route_confirmed | route_overridden
  -> planned
  -> content_ready
  -> local_gates_passed
  -> awaiting_paid_approval
  -> provider_submitted
  -> provider_completed
  -> local_finishing
  -> qc_pass
  -> human_review
  -> package_ready
```

Failure states should identify the blocked stage instead of collapsing everything into `failed`:

- `blocked_content`: missing evidence, unclear claim, or unapproved identity/voice
- `blocked_route`: material is mixed or underspecified and the user has not selected the primary viewer outcome
- `blocked_local_gate`: duration, ASR, visual, tool, or configuration failure
- `blocked_paid_gate`: missing authorization, failed authentication, insufficient reserve, or quota breach
- `provider_pending`: a persisted provider job is still processing
- `blocked_qc`: generated media exists but final acceptance failed

## 1. Intake, existing-state audit, and content routing

Resolve the actual project root. Read current configuration, manifests, ledgers, run locks, and provider IDs before planning new work. If an unfinished provider job exists, recovery takes priority over new creation.

Record:

- target platforms and package-only or publishing scope
- canvas, frame rate, duration, language, and accessibility requirements
- approved identity, avatar/look, voice, and preview evidence
- provider route and whether paid work is authorized
- current live quota or reserve requirements
- existing immutable source snapshots and job IDs

Classify the material before drafting or generating:

- `explanatory`: the viewer primarily needs to understand a concept, mechanism, history, or evidence set.
- `opinion`: the viewer primarily needs to hear a judgment, comparison, warning, or recommendation.
- `courier_knowledge`: the viewer primarily needs to make a fast-network operating decision about profit, delivery rights, customer touchpoints, exception responsibility, labor stability, compliance, cash flow, or operating risk.
- `mixed`: explanation and judgment are both central and neither has a clear priority.

Present the route and its reasoning to the user. Persist `routeConfidence`, `routeReason`, and `confirmationStatus`. Do not enter `content_ready`, submit a provider job, or spend credits while the route is `awaiting_user`. See [content-routing.md](content-routing.md).

## 2. Content package

Create one package per intended video. Keep the source topic immutable and store derived decisions separately. The package should contain:

- one core claim and the viewer action
- evidence and source URLs or source-file references
- factual boundaries and prohibited assertions
- final narration and critical pronunciation terms
- scene plan with claim, source, action, reading hold, subtitle exclusion zone, avatar placement, and risk
- cover text and one universal publishing copy with title, body, and tags
- actual content or review skills used, when relevant
- Shotcraft card, source binding, motion beat, read hold, avatar anchor, subtitle exclusion zone, and risk for every substantive shot

See [content-and-research.md](content-and-research.md) and the route-specific reference selected after confirmation.

## 3. Shotcraft production order

Run the visual production in this fixed order:

1. Lock the brief, audience, source data, core claim, viewer action, and delivery profile.
2. Assign one shot card to every substantive shot and define its motion beat plus reading hold.
3. Freeze or prepare assets and record their source, capture date, checksum, and layout manifest.
4. Build the visual block and prove its timing with deterministic values.
5. Add narration, music, and SFX only after visual timing is stable.
6. Assemble transitions and captions, then inspect the target canvas and safe area.
7. Run the project check, static validator, and media quality gate.
8. Decode the final file and read back its frames, dimensions, frame rate, duration, streams, and audio metrics.

The adapter does not replace the selected provider, renderer, frame rate, canvas, or delivery contract. See [shotcraft-production.md](shotcraft-production.md) for card definitions, frozen-asset rules, and the `problem-inventory-dashboard` visual system.

## 4. Free local gates

Before any paid provider action:

1. Run configuration and dependency preflight.
2. Synthesize or inspect narration locally.
3. Check duration, silence, basic level, ASR, and critical terms.
4. Create the semantic visual plan and validate node count, source binding, collisions, title length, subtitle zones, and CTA exclusivity.
5. Estimate paid seconds and confirm the selected jobs remain inside the configured batch budget.
6. For a new identity, look, or voice, stop for preview approval.

## 5. Provider phase

Verify authentication and live account state in the current run. Keep the account report minimal. For each job:

1. Hash the exact approved input.
2. Upload once and persist the returned asset ID immediately.
3. Create once and persist the returned video ID before polling.
4. Poll the existing ID to a terminal state.
5. Download without logging temporary URLs.
6. Fully decode the downloaded master before moving it atomically into the job directory.

Never advance from `provider_submitted` by submitting a duplicate. See [recovery-and-idempotency.md](recovery-and-idempotency.md).

## 6. Local finishing

A common hybrid layout uses:

- opening: full-screen presenter
- middle: evidence, relationship, and action visuals with a non-obstructive avatar overlay
- ending: full-screen presenter or a single, non-competing CTA

Generate captions from final audio timing. Choose music by topic rather than one universal track, duck it under speech, and master the authoritative content video first. Produce the main cover, convert it to a silent 0.60-second clip, and prepend it to the finished content video. Shift the content video, narration, and burned captions together by 0.60 seconds, and force a keyframe at 0. Produce one plain-text publishing-copy file containing only title, body, and tags.

The default user-facing delivery contains only the cover-integrated MP4 and the publishing-copy text file. Keep the independent cover, presenter master, narration, captions, music, checklist, contact sheet, risk review, state, and manifest inside the project for audit and recovery. See [delivery.md](delivery.md).

## 7. Completion rule

A successful provider call is not completion. Require:

- final MP4 exists, is non-empty, and fully decodes
- frame 0 is a keyframe and visually matches the approved cover
- the cover remains unchanged and silent through the 0.60-second intro
- content picture, narration, and captions all begin after the intro with their original internal timing unchanged
- delivered duration equals authoritative content duration plus 0.60 seconds within one-frame tolerance
- expected video and audio streams, dimensions, frame rate, codecs, and duration
- final ASR and critical-term results
- loudness and true-peak acceptance
- black/freeze/silence and safe-area review
- contact sheet and representative semantic keyframes
- final manifest agrees with measured media and provider ledger
- project tests pass
- no pending provider action remains
- human viewing and publishing remain explicit follow-up actions

For a batch, advance cursors only after every selected job satisfies the declared atomic completion rule.
