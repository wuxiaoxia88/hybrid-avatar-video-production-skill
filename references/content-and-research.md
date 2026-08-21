# Content and research contract

Use this reference when a video contains factual claims, business advice, policy, prices, dates, company actions, or platform rules.

## Route-specific claim contract

The content route changes the editorial question, not the evidence standard:

- `explanatory`: state what the viewer should understand, then separate definition, mechanism, evidence, and example.
- `opinion`: state which judgment the viewer should reconsider, then label facts, inferences, recommendations, and uncertainty separately.
- `courier_knowledge`: state which network or outlet decision the viewer should make, then examine profit, delivery rights, customer touchpoints, exception responsibility, labor stability, compliance, cash flow, and operating risk.

Do not turn an opinion into a fact merely because it sounds confident. Do not turn a user case into an industry average. If the source does not support a universal claim, keep it conditional or attribute it to the source.

## One-core-claim rule

Each short video should have one sentence that can complete:

```text
After watching, the viewer should believe or do: ________.
```

Supporting material can deepen that claim but should not compete with it.

## Source hierarchy

Prefer, in order:

1. user-provided primary material
2. official policy, filing, product, or company source
3. original research or dataset
4. clearly attributed secondary analysis

For policy, dates, amounts, company actions, and current platform behavior, verify against a current primary source. If confirmation is unavailable, state the uncertainty in the narration instead of laundering it into certainty.

## Identity and experience

Do not fabricate first-person experience, customer outcomes, operating numbers, or endorsements. User-provided experience should be traceable to the supplied material and desensitized before public use.

## Content package minimum fields

- immutable source topic or prompt
- core claim
- audience and intended action
- evidence list with source and supported statement
- uncertainty or prohibited-claim boundaries
- final narration
- critical terms and pronunciation hints
- visual scenes linked to source text
- cover copy and one universal `publishCopy` containing only title, body, and tags
- AI-generated-media disclosure when applicable

## Universal publishing copy

Generate one `publishCopy` for every target platform unless the user explicitly requests variants:

- `title`: preferably 12–28 Chinese characters or a similarly compact localized equivalent; lead with the operating tension, avoid stacked punctuation, and do not name a platform.
- `body`: preferably 80–220 Chinese characters or a similarly concise localized equivalent; use `problem or misconception → useful judgment → supported action`, short paragraphs, and no fabricated results or first-person case.
- `tags`: 3–5 topic-specific tags, each beginning with `#`; avoid generic reach-bait such as `#热门` or `#上热门`.

Put a required AI-generated-media disclosure inside `body`. Do not add a fourth delivery field, platform instructions, production notes, or publication status.

## Revision rule

When a deterministic gate fails, revise only what the evidence supports. Preserve the source topic and the core claim unless the user approves a change in direction. Keep a bounded revision count so an automation cannot rewrite indefinitely or drift into paid work.
