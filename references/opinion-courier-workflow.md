# Opinion and courier-knowledge workflow

Use this route for thesis-led commentary, practical judgment, and courier-network knowledge sharing. It is intentionally different from a neutral science-pop explainer: the video must make the decision, trade-off, responsibility boundary, or operating implication legible without laundering an opinion into a fact.

## Shared editorial contract

Write one core claim that can be completed as:

```text
After watching, the viewer should reconsider or do: ________.
```

Label the material internally as:

- fact: directly supported by a source or supplied record;
- case: a bounded example, anonymized when needed;
- inference: reasoning from the evidence;
- recommendation: the action proposed to the viewer;
- needs_review: not evidence until verified or explicitly attributed.

Do not put research notes, correction history, recording explanations, or internal production jargon into the final narration. Keep the voice short, natural, and audience-facing.

## `opinion` submode

Use:

1. concrete conflict or mistaken assumption;
2. clear thesis;
3. facts that support or limit the thesis;
4. trade-off and exception;
5. practical recommendation;
6. boundary: where the judgment should not be generalized.

Strong language is allowed when it is clearly framed as judgment. Do not use certainty, invented personal experience, or unsupported figures to create authority.

## `courier_knowledge` submode

Use the network-owner lens. Ask how the decision changes:

- profit and cash flow;
- delivery rights and customer touchpoints;
- exception responsibility and appeal paths;
- labor stability and actual workload;
- compliance and consent boundaries;
- cost after subsidies, discounts, or temporary incentives end.

Prefer a small, measurable test over a universal rollout. Identify the stop condition, the owner of the exception, and the next number or observation to review. User-provided cases remain cases; do not turn them into public industry averages.

If a policy, price, date, company action, or platform rule is unconfirmed, preserve the uncertainty in the wording, for example “网传” or “如果落地”, and verify a primary source before release when the claim matters.

## Visual and cover treatment

- Open with the operating conflict or judgment, not a generic definition.
- Use route-specific evidence, cost tables, exception paths, customer touchpoints, and bounded industry visuals in the middle.
- Keep the presenter or circular avatar subordinate to the evidence and captions.
- Use the approved 1080×1920 master safe area by default: `x=40–1040`, `y=240–1680`, unless the confirmed delivery contract requires another canvas.
- Do not show face sheets, waybills, addresses, phone numbers, QR codes, customer data, or unapproved company claims.
- End with one practical action or decision boundary, not multiple competing CTAs.

## Production gates

Before paid generation:

1. lock the source item and revision with `pain_id`, version, and SHA-256 when a knowledge-base queue is involved;
2. complete the rewrite, hook, flow, and content-risk review;
3. obtain user approval of the exact script and selected identity/look;
4. predict duration and credit use, then verify the live reserve;
5. keep the provider job idempotent and the publishing gate closed.

After generation, align Chinese captions to the approved script rather than shipping raw ASR text. Deliver the no-subtitle master, final video, audio, captions, BGM, cover, source/risk boundaries, QC, and manifest. The normal final state is `completed_not_published` until the user separately approves publication.
