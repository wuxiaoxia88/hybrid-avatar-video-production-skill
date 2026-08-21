# Streamlined final delivery

Use this contract after the script, look, cover, narration, final render, and risk review have passed their gates.

## User-facing artifacts

Deliver only:

1. One complete MP4 with the approved cover integrated into its opening.
2. One UTF-8 plain-text publishing-copy file.

Keep the independent cover, provider master, narration, captions, music, QC, risk review, state, ledger, and manifest inside the project. They remain required production evidence but are not part of the default handoff.

## Cover intro

- Show the approved cover without alteration for 0.60 seconds.
- Keep the cover interval silent.
- Start the complete authoritative content video, narration, and burned captions together at 0.60 seconds. Shift them as one unit so their internal synchronization does not change.
- Force a video keyframe at 0 so platforms can reliably decode the first frame.
- Increase the delivered duration by 0.60 seconds; keep provider usage and authoritative content duration recorded separately from delivery duration.
- Preserve required AI-content disclosure in the publishing body and in media metadata when supported.
- Prefer concatenating a generated silent cover clip with the already finished content video. Do not retime narration and captions independently.

Use [the local integration script](../scripts/integrate_cover.py) when the project does not already provide an equivalent tested compositor:

```bash
python3 scripts/integrate_cover.py \
  --cover /absolute/path/to/cover.png \
  --source /absolute/path/to/content.mp4 \
  --output /absolute/path/to/final.mp4 \
  --duration 0.6
```

## Publishing-copy text

The file contains exactly these three labeled fields and no Markdown syntax:

```text
标题：
...

正文：
...

标签：
#... #... #...
```

Use one universal version unless the user explicitly requests platform-specific alternatives. The body should open with the central tension, give the useful judgment or action, and end naturally. Put any required AI-content disclosure inside the body rather than creating a fourth field.

Do not include publication status, production notes, source notes, risk-report text, file inventories, or provider identifiers in this text file.

## Acceptance

- MP4 fully decodes and retains the expected dimensions, frame rate, and codecs; its duration equals the authoritative content duration plus 0.60 seconds within one-frame tolerance.
- Frame 0 is a keyframe and visually matches the approved cover.
- Review frames near 0.04 seconds, near 0.52 seconds, and after 0.60 seconds.
- The opening interval is silent; content video, narration, and captions begin together after it and remain aligned.
- The publishing-copy file is valid UTF-8 and contains only title, body, and tags.
