# Explanatory knowledge workflow

Use this route for science-pop, concept explanation, mechanism, history, process, and evidence-led educational videos. It preserves the existing explanatory style of this Skill.

## Editorial contract

The viewer should leave with an accurate mental model, not merely a strong feeling. Write one core claim that can be completed as:

```text
After watching, the viewer should understand: ________.
```

Build the script in this order when appropriate:

1. Name the question or misconception.
2. Define the central term in plain language.
3. Explain the mechanism, sequence, or causal boundary.
4. Show the strongest evidence and attribute it.
5. Give one concrete example without overgeneralizing it.
6. Close with a bounded takeaway or viewer question.

Do not add a dramatic conclusion that the evidence does not support. Keep historical, scientific, policy, and current-platform claims tied to their sources and dates.

## Visual treatment

- Use diagrams, timelines, relationships, sourced screenshots, and clearly attributed B-roll for the explanatory middle.
- Use the presenter full-screen where it improves orientation or conclusion; use a bounded avatar overlay only when it does not cover evidence or captions.
- Give each visual a source or an explicit label such as example, analogy, inference, or reconstruction.
- Keep one dominant conclusion and avoid a competing sales-style CTA.

The shared production backend still handles narration, ASR, captions, music ducking, cover composition, full decode, and manifest creation. Route-specific visual choices belong in the content package, not in hard-coded provider parameters.

## Gates

Before paid generation, verify:

- the evidence supports the exact narration, including numbers, dates, names, and causal language;
- critical terms and pronunciation are listed;
- the visual plan distinguishes evidence from illustration;
- the user approved the route and the final script;
- the predicted duration and paid usage fit the current budget.

If the source is actually asking the viewer to choose, judge, or change an operating practice, stop and reroute to `opinion` or `courier_knowledge` rather than forcing an explanatory ending.
