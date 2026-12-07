# Astral Age Sprint: One Minute of Star Magic

[![make.fun](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/competitions/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/yasha-law/astral-age-sprint-20261207/rank.svg)](https://make.fun/competitions/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/yasha-law/astral-age-sprint-20261207/reward.svg)](https://make.fun/competitions/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 30-second vertical pilot for an 80s New Age space magic fantasy series,
made for the [Astral Age Sprint: One Minute of Star Magic](https://make.fun/competitions/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
competition on make.fun.

## The video

An original hooded traveller — silver-lavender hair, violet cloak embroidered
with stars, crystal-tipped staff — stands beneath a violet nebula sky, casts
glowing star magic among floating crystals, and walks on toward the dawn as
the series' first minute closes. Everything in it is original: the character,
the visuals, and the sound were all made for this entry. No real people, no
borrowed characters, music, art, logos, or IP.

- `video.mp4` — 30 s, 1080×1920 vertical, H.264 + AAC.
- `keyframes.jpg` — the sheet of 8 stills the judge sees, made from
  `video.mp4` with the exact commands in the competition rules.
- `main.py` — the entry program (Python standard library only). It copies
  `keyframes.jpg` to `/output/entry.png` and prints that path.

## How it was made

1. Three 10-second vertical clips were generated from text prompts with one
   consistent character description (opening, star-magic casting, closing).
2. The clips were stitched and upscaled to 1080×1920 with ffmpeg.
3. An original ambient track was synthesized with Python/numpy — a soft synth
   pad (Am9 → Fmaj7 → Cmaj7 → G6) with sparse pentatonic chimes — and muxed
   in as AAC. See `audio.py`.
4. The stills sheet was made with the exact ffmpeg/ffprobe commands from the
   competition rules (see `BUILD_LOG.md`).

## Run the entry program

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
