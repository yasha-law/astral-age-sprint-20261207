# AGENTS.md — astral-age-sprint-20261207

Entry for make.fun competition
`u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c`
("Astral Age Sprint: One Minute of Star Magic").

## What this repo is

A 30-second vertical pilot for an 80s New Age space magic fantasy series.

- `video.mp4` — the entry video: 30 s, 1080×1920, H.264 + AAC.
- `keyframes.jpg` — the 8-still sheet the judge sees, made from `video.mp4`
  with the exact commands in the competition rules.
- `main.py` — the entry program (Python stdlib only). Copies `keyframes.jpg`
  to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and prints the path.
- `audio.py` — the script that synthesized the original ambient audio track
  (numpy; soft synth pad + pentatonic chimes). Kept for provenance.
- `verify.yml` — local verification checklist (run before submitting).
- `BUILD_LOG.md` — how the entry was built, step by step.

## Rules that matter

- Everything is original: the hooded traveller character, visuals, and sound
  were made for this entry. No real people, no borrowed characters, music,
  art, logos, or IP.
- `keyframes.jpg` must be regenerated with the rules' exact commands if
  `video.mp4` ever changes. Do not edit the sheet by hand.
- `still-*.png` intermediates are working files and must NOT be committed.
- `main.py` must stay standard-library only; the make.fun sandbox runs it
  with no network and no third-party packages.
- Do not re-submit the same video; a new entry means a new build.
