# Shotcraft production adapter

This reference adapts the useful parts of the Shotcraft method to hybrid
avatar videos. It is an adapter for planning and quality control; it does not
replace the selected provider, renderer, frame rate, canvas, or delivery
contract.

## Fixed production order

Every substantive video follows this order:

1. Lock the brief, audience, source data, core claim, viewer action, and
   delivery profile.
2. Assign one shot card to every substantive shot and define its motion beat
   plus reading hold.
3. Freeze or prepare assets and write a source/date/checksum/layout record.
4. Build the visual block and prove its timing with deterministic values.
5. Add narration, music, and SFX only after visual timing is stable.
6. Assemble transitions and captions, then inspect readability in the target
   canvas and safe area.
7. Run the project check, static validator, and media quality gate.
8. Decode the final file, inspect first/last and representative frames, and
   read back dimensions, frame rate, duration, streams, and audio metrics.

Do not skip from a script directly to a provider render. A successful static
check is not proof that the final media is acceptable.

## Shot-card vocabulary

Use the smallest card that describes the viewer's reading task:

| Card | Use it for | Motion contract |
| --- | --- | --- |
| `chart-live-moves` | counts, comparisons, trends, or a decisive metric | reveal once, then settle for reading |
| `panel-grid-moves` | a small set of signals, options, or categories | assemble progressively and hold the complete grid |
| `timeline-travel` | chronology, inventory, or a route through stages | reveal in one direction and keep the order stable |
| `gauge-readout-moves` | ranking, threshold, or a single priority | count or sweep once, then freeze the readout |
| `integration-hub-map` | inputs converging on one conclusion or action | connect the path and leave one clear endpoint |

Each shot plan entry should record `shotcraftCard`, `sourceText`,
`mainAction`, an `approvedHoldSeconds` or `holdReadSeconds` value,
`subtitleExclusionZone`, `avatarAnchor`, and `risk`. The default minimum
read/hold beat is 0.65 seconds; use a longer hold when the card contains dense
copy or multiple numbers.

## Problem-inventory dashboard

When the viewer needs to discover, diagnose, or prioritize operational
problems, use the `problem-inventory-dashboard` visual system. It may be
implemented by the project's existing dashboard renderer. The default five
beat sequence is:

1. tool versus problem — establish the diagnostic contrast;
2. signal cards — show the recurring operational signal categories;
3. problem inventory — make the accumulated issue set countable;
4. priority matrix — rank by frequency, loss, and controllability;
5. first action — end on one executable next step.

The system is a semantic layout grammar, not a license to invent numbers.
Every number, label, node, and edge must be bound to the source package or be
clearly marked as an illustrative placeholder. Do not cover the whole middle
with one generic relationship graph, and do not add a second competing CTA.

Other content routes may use the same card vocabulary with a different visual
system. The route and the visual system must remain explicit in the content
package and visual plan.

## Frozen assets and deterministic rendering

Use local, frozen inputs for captures and render-time assets. Record:

- source file or URL and what claim it supports;
- capture or freeze date;
- SHA-256 of the input;
- layout/safe-area manifest;
- an empty-state plate when a real product or web page is involved.

Do not use sensitive live data, live network fetches, browser timers, wall-clock
time, or unseeded randomness as render-time dependencies. If randomness is
needed for a controlled effect, seed it and record the seed. Keep portrait and
landscape geometry separate; recalculate the safe area for the target canvas.

## Visual and media acceptance

The visual plan must prove source binding, node/edge validity, title length,
avatar placement, caption exclusion, safe-area clearance, and reading holds.
The final review must include a contact sheet and representative semantic
frames. Also require the normal hybrid-avatar gates: final ASR and critical
terms, full decode, loudness, true peak, no unintended black/freeze/silence,
cover similarity, first-frame keyframe, and the integrated silent 0.60-second
cover contract when enabled.

Keep the authoritative content video, narration, music, captions, cover,
manifest, and QC reports internally available for diagnosis and recovery. The
user-facing delivery remains the configured package-only contract.
