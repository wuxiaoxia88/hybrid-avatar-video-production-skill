# Media quality control

Use this reference after local finishing and before reporting a package as ready.

## Structural checks

- expected video and audio streams exist
- width, height, frame rate, codecs, and duration match configuration
- the file fully decodes with `ffmpeg -xerror`
- manifest, final audio duration, provider ledger, and `ffprobe` agree within the declared tolerance
- frame 0 is a keyframe and matches the approved cover within the chosen visual-comparison tolerance
- the cover remains unchanged for the configured 0.60-second interval
- the cover interval is silent, and content picture, narration, and captions begin together after it
- delivered duration equals authoritative content duration plus the cover interval within one-frame tolerance

A container-duration difference up to one video frame can be normal. When authoritative audio, manifest, and job state agree, do not regenerate valid paid media merely to eliminate sub-frame rounding.

## Audio checks

- final ASR passes or has an explicit human-review result
- critical terms match after appropriate language normalization
- no unintended long silence, clipping, or missing speech
- integrated loudness is inside the configured range
- true peak does not exceed the configured limit
- music supports the topic and ducks under speech

Keep narration and music masters available separately for diagnosis.

## Visual checks

- no unexpected black frames or unintended freezes
- intended reading holds are explicitly approved rather than mistaken for rendering failure
- captions, titles, nodes, lines, face overlay, product, and CTA do not collide
- core elements remain inside the safe area
- every substantive shot has a supported Shotcraft card, a visible motion beat, and an approved read hold of at least the configured minimum
- graph nodes are source-bound, connected, non-duplicated, and readable
- dashboard beats, numbers, labels, and edges are source-bound or explicitly marked as illustrative
- only one CTA dominates the ending
- font files load and rendered colors have the expected channel interpretation

Generate a contact sheet plus representative semantic keyframes. Automated geometry checks do not replace human viewing.

For a cover-integrated delivery, include frames near 0.04 seconds, near the end of the cover interval, and after 0.60 seconds in visual review. Compare the first two samples with the approved cover and confirm the first content caption appears only after the cover interval.

## Suggested commands

Full decode:

```bash
ffmpeg -v error -xerror -i /absolute/path/to/final.mp4 -map 0 -f null -
```

Stream and duration inspection:

```bash
ffprobe -v error -show_streams -show_format -of json /absolute/path/to/final.mp4
```

The bundled `scripts/media_qc.py` performs these structural checks and an EBU loudness measurement using the project configuration. Pass `--cover /absolute/path/to/cover.png` to add first-frame keyframe, two-sample cover similarity, and silent-intro checks.

## Completion evidence

Store measurements, tool versions, input checksums, frozen-asset source/date records, layout-manifest paths, ASR report, contact sheet paths, representative frame paths, and human-review status in the final manifest. A screenshot or a successful command alone is not sufficient completion evidence.
