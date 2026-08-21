# Streamlined final delivery

Use this contract after the script, look, cover, narration, final render, and risk review have passed their gates.

## User-facing artifacts

Deliver only:

1. One complete MP4 with the approved cover integrated into its opening.
2. One UTF-8 plain-text publishing plan.

Keep the independent cover, provider master, narration, captions, music, QC, risk review, state, ledger, and manifest inside the project. They remain required production evidence but are not part of the default handoff.

## Cover intro

- Show the approved cover without alteration from 0–0.45 seconds.
- Fade the cover out from 0.45–0.60 seconds.
- Start authoritative narration at 0; do not delay the audio or shift the existing timeline.
- Force a video keyframe at 0 so platforms can reliably decode the first frame.
- Preserve required AI-content disclosure on the cover and in media metadata when supported.
- Prefer an overlay on the completed timeline. Do not prepend silence or lengthen the video merely to show the cover.

Keep the first caption timed to speech. It may be briefly hidden by the cover, but it must remain readable after the fade; adjust only the first cue when a real review shows that the spoken opening becomes inaccessible.

## Publishing-plan text

The file contains exactly these three labeled fields and no Markdown syntax:

```text
Title: ...

Body:
...

Tags: #... #... #...
```

Use one universal version unless the user explicitly requests platform-specific alternatives. The body should open with the central tension, give the useful judgment or action, and end naturally. Put any required AI-content disclosure inside the body rather than creating a fourth field.

Do not include publication status, production notes, source notes, risk-report text, file inventories, or provider identifiers in this text file.

## Acceptance

- MP4 fully decodes and retains the expected dimensions, frame rate, codecs, duration, and audio start.
- Frame 0 is a keyframe and visually matches the approved cover.
- Review frames at 0, during the fade, and after 0.60 seconds.
- Audio begins at 0 and remains aligned with captions and picture.
- The publishing-plan file is valid UTF-8 and contains only title, body, and tags.
