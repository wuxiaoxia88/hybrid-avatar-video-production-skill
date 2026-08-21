# Media quality control

Use this reference after local finishing and before reporting a package as ready.

## Structural checks

- expected video and audio streams exist
- width, height, frame rate, codecs, and duration match configuration
- the file fully decodes with `ffmpeg -xerror`
- manifest, final audio duration, provider ledger, and `ffprobe` agree within the declared tolerance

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
- graph nodes are source-bound, connected, non-duplicated, and readable
- only one CTA dominates the ending
- font files load and rendered colors have the expected channel interpretation

Generate a contact sheet plus representative semantic keyframes. Automated geometry checks do not replace human viewing.

## Suggested commands

Full decode:

```bash
ffmpeg -v error -xerror -i /absolute/path/to/final.mp4 -map 0 -f null -
```

Stream and duration inspection:

```bash
ffprobe -v error -show_streams -show_format -of json /absolute/path/to/final.mp4
```

The bundled `scripts/media_qc.py` performs these structural checks and an EBU loudness measurement using the project configuration.

## Completion evidence

Store measurements, tool versions, input checksums, ASR report, contact sheet paths, representative frame paths, and human-review status in the final manifest. A screenshot or a successful command alone is not sufficient completion evidence.
