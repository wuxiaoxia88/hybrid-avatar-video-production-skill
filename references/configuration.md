# Configuration guide

Use this reference when adapting [the sample configuration](../assets/pipeline.example.json). Values are examples until confirmed against the user's project, platform, provider, and budget.

## Portable starting values

| Area | Example | Adapt when |
|---|---:|---|
| Canvas | 1080×1920 | The target is not a vertical short-video platform |
| Frame rate | 25 fps | Source or delivery requires another rate |
| Video/audio codecs | H.264/AAC | The delivery contract requires another format |
| Duration | target 55 s, range 45–75 s | Platform, editorial, or provider limits differ |
| Full-screen opening/ending | about 10 s each | Narration rhythm or presenter format differs |
| Safe margins | L90/R180/T180/B360 px | Actual UI overlays or platform preview prove otherwise |
| ASR CER | pass ≤0.04; review ≤0.07 | Language and recognizer characteristics differ |
| Integrated loudness | -16 to -14 LUFS | A platform or broadcaster provides another target |
| True peak | ≤-0.8 dBTP | The delivery specification differs |
| Batch slots | 3 | Budget, schedule, review capacity, or provider quota differs |
| Cover intro | 0.60 s static and silent; content starts after it | The user explicitly chooses another tested intro |
| Shotcraft read hold | ≥0.65 s per substantive shot | Copy density or the target canvas requires a longer hold |
| Asset capture | frozen local inputs with source/date/SHA-256/layout records | The project has a reviewed, auditable capture policy |

These values describe one proven vertical workflow; they are not universal platform requirements.

## Values that must be configured

- `projectRoot` and output paths
- source directories and discovery rules
- provider mode and current tool/server name
- voice provider, model, voice ID, language, and consent status
- avatar provider, engine, avatar/look ID, and approval status
- minimum credit reserve and maximum paid seconds
- schedule and timezone
- platform list and disclosure text
- user-facing delivery artifacts, cover-intro timing, and publishing-copy fields
- ASR language and critical-term behavior
- Shotcraft adapter, profile, production order, shot-card vocabulary, minimum read hold, frozen-asset policy, and deterministic-render policy
- visual system and route-specific visual-system mapping, including whether `problem-inventory-dashboard` applies

Do not leave `configure-me` placeholders in a live configuration.

## Shotcraft and visual-system settings

Keep the adapter explicit in both configuration and each visual plan. The
FYF portrait profile uses `shotcraft-bridge`, `shotcraft-fyf-v1`, and the five
portable cards listed in [shotcraft-production.md](shotcraft-production.md).
Set `minimumReadHoldSeconds` to at least `0.65`, record a frozen local asset
manifest, and reject render-time network fetches, browser timers, wall-clock
values, sensitive live data, and unseeded randomness.

Use `semantic-knowledge-graph` as the general middle visual system only when
its nodes and edges are source-bound. For a diagnosis or prioritization topic,
`problem-inventory-dashboard` can route the middle through a dashboard-style
renderer using the five prescribed beats. The visual system is a production
decision recorded in the content package, not an automatic replacement for
the selected content route.

## Safe-area calculation

For a canvas `width × height`, the usable rectangle is:

```text
x = left .. width - right
y = top  .. height - bottom
```

The preflight script rejects margins that leave no usable area. Visual QA must still inspect platform chrome, captions, face placement, product placement, and CTA collisions.

## Audio decisions

Keep a distinct narration master before adding music. Prefer segmented synthesis when it materially improves delivery or enables a localized pronunciation repair. Store segment text, model, voice ID, input hash, and measured duration without storing credentials.

If a single term fails post-render ASR, regenerate only the affected local segment when possible and reuse valid paid provider footage. Do not recreate a paid presenter job unless the corrected narration actually changes the provider-bound input and the user authorizes the new charge.

## Live provider values

The following are never trustworthy as static documentation:

- balance and reset time
- credit-to-duration conversion
- supported engines and request fields
- upload capability and timeout behavior
- plan entitlements and daily limits

Read them from the connected account or current official documentation during the run. A configured reserve is the user's budget policy, not a statement about provider pricing.

## Workflow versioning

Write `workflowVersion` into every job and manifest. Continue historical jobs under their recorded version and provider IDs. Do not silently migrate an interrupted paid job to a new route.
