# Content routing and confirmation

Use this reference before drafting a script, selecting a visual treatment, or calling a paid provider. The router recommends a workflow; it does not replace the user's editorial choice.

## Route definitions

### `explanatory`

Choose this when the primary viewer outcome is understanding a concept, mechanism, history, process, or evidence set. The source may contain an argument, but the video succeeds when the viewer can explain the subject accurately afterward.

Typical structure: definition → mechanism or timeline → sourced evidence → concrete example → bounded takeaway.

Load [explanatory-workflow.md](explanatory-workflow.md).

### `opinion`

Choose this when the primary viewer outcome is changing a judgment, evaluating a trade-off, accepting a warning, or taking a position. A source can be factual and still be opinion-led if the editorial value is the conclusion drawn from it.

Typical structure: conflict or hook → thesis → facts and counterfacts → implication → recommendation and boundary.

Load [opinion-courier-workflow.md](opinion-courier-workflow.md).

### `courier_knowledge`

Choose this when the viewer is a courier network, outlet owner, manager, or operator and the material should improve an operating decision. The content may explain a concept, but the dominant outcome is a practical decision about profit, delivery rights, customer touchpoints, exception responsibility, labor stability, compliance, cash flow, or operating risk.

Typical structure: operating misjudgment → responsibility and cost structure → concrete exception → small test or action → stop condition.

Load [opinion-courier-workflow.md](opinion-courier-workflow.md) and use its courier-operations subsection.

### `mixed`

Use this when the source equally needs a neutral explanation and an argued judgment, or when the intended audience and action are unclear. Do not silently blend the styles. Ask the user which outcome should dominate, or present two short route options.

## Decision procedure

Assess four dimensions from the material itself:

1. Viewer outcome: understand, reconsider, or make an operating decision?
2. Claim shape: definition/mechanism, thesis/trade-off, or domain-specific action?
3. Audience: general viewer, professional audience, or courier operator?
4. Evidence role: facts are the destination, facts support a judgment, or facts bound an operating recommendation?

Use semantic evidence, not keyword counts. A title containing “为什么” can still be opinion-led, and a title containing “观点” can still be explanatory. Read enough of the source to identify the core claim and intended action.

Recommended precedence:

- If a courier operator must choose or change an operating practice, prefer `courier_knowledge`.
- Otherwise, if a judgment, warning, comparison, or recommendation is the primary viewer outcome, prefer `opinion`.
- Otherwise, if understanding a concept or evidence set is the primary outcome, prefer `explanatory`.
- If two routes remain materially plausible, use `mixed` and stop for a choice.

Confidence is `high` only when the viewer outcome and audience are explicit, `medium` when one is inferred, and `low` when both require assumptions. Low-confidence and mixed routes remain blocked until clarified.

## Confirmation packet

Before script work, show:

- recommended route and Chinese label
- confidence
- one-sentence viewer outcome
- two or three source-based reasons
- the selected reference and what will change in tone, visuals, evidence treatment, and ending
- what the route does not authorize yet: paid generation, publishing, or unapproved claims

Accept natural-language confirmation or an explicit override. Persist:

```json
{
  "contentRoute": "courier_knowledge",
  "routeConfidence": "high",
  "routeReason": "The material asks an outlet owner to compare delivery choices and test a cost boundary.",
  "routeEvidence": [
    "The source is addressed to network operators.",
    "The requested result is an operating decision with a measurable next action."
  ],
  "confirmationStatus": "confirmed",
  "confirmedAt": "2026-01-01T00:00:00Z",
  "overrideReason": null
}
```

If the user overrides the recommendation, preserve the original recommendation and add the user's reason. Do not rewrite the source into the newly selected style until the override is recorded.

## Routing failure conditions

Stop with `blocked_route` when:

- the source contains several unrelated claims and no primary outcome;
- the intended audience and viewer action remain unclear after reading the source;
- the user has not confirmed the route after seeing the recommendation.

An unverified policy, price, date, company action, or private case does not prevent a route recommendation. Mark the affected claim `needs_review`, keep it out of factual support, and block script approval or paid production until the evidence and permission boundary are resolved.
