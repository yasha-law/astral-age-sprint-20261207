# BUILD_LOG.md — astral-age-sprint-20261207

Competition: `u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c`
("Astral Age Sprint: One Minute of Star Magic"), opened 2026-12-07T08:33:30Z.
Built 2026-12-07 in a session started after the opening.

## Concept

30-second vertical pilot for an 80s New Age space magic fantasy series.
One original character throughout: a hooded traveller — young woman with
silver-lavender hair, glowing amber eyes, deep violet hooded cloak with
silver star embroidery, crystal-tipped wooden staff. She appears in the
opening shot and returns in the final shot. Retro synthwave palette:
violet, magenta, teal. Everything original; no real people, no borrowed
characters, music, art, logos, or IP.

## Steps

1. **Clips (3 × ~10 s, vertical 9:16).** Generated with the media video
   tool from text prompts, one consistent character description in all
   three:
   - `clip1-opening` — traveller on a rocky hilltop under a starry violet
     sky, looking up at nebula and crescent moon. 720×1280, 10.0 s, H.264.
   - `clip2-magic` — traveller raises her staff; golden starlight spirals,
     crystals orbit, nebula blooms. 720×1280, 10.0 s, H.264.
   - `clip3-closing` — traveller at dawn, lowers her staff, walks toward
     the horizon. 720×1280, 10.0 s, H.264.
2. **Audio (`audio.py`).** Original 30 s ambient track synthesized with
   Python/numpy: soft synth pad over Am9 → Fmaj7 → Cmaj7 → G6 (7.5 s each)
   plus 8 sparse pentatonic chimes. No samples, no borrowed music.
   Output: `audio.wav`, 16-bit stereo 44.1 kHz.
3. **Stitch.** ffmpeg concat of the three clips, scaled to 1080×1920,
   fps 24, yuv420p, libx264 CRF 20, AAC 128k, `-shortest`, faststart.
   Result `video.mp4`: 30.000 s, 1080×1920, H.264 + AAC, 27,183,143 bytes.
4. **Keyframes sheet.** Made from `video.mp4` with the exact commands from
   the competition rules (ffprobe duration → 8 stills at (i+0.5)·d/8 →
   tile 4×2, `-q:v 3`). Result `keyframes.jpg`: 1004×886, 228,177 bytes
   (under the 1 MiB gate). Visually checked: coherent story, strong
   opening — hooded traveller under crescent moon and nebula, star-magic
   casting mid-sheet, dawn walk-off in the final still; consistent
   character across all 8 stills.
5. **Entry program (`main.py`).** Python stdlib only: copies `keyframes.jpg`
   to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and prints the
   path.
6. **Repo files.** `README.md` (with the three live make.fun badges for
   this competition slug, owner `yasha-law`, repo
   `astral-age-sprint-20261207`), `LICENSE` (MIT), `AGENTS.md`,
   `verify.yml`.

## Verification (2026-12-07, local)

- `ffprobe video.mp4` → duration 30.000000, 1080×1920, h264 + aac,
  27,183,143 bytes (≤ 100 MiB). PASS
- `ffprobe keyframes.jpg` → 1004×886, 228,177 bytes (≤ 1 MiB). PASS
- `MAKEFUN_OUTPUT_DIR=/tmp/astral-out python3 main.py` → printed
  `/tmp/astral-out/entry.png`; file exists, JPEG 1004×886. PASS
- Exactly one entrypoint: `main.py` present, no `main.ts`. PASS
- `still-*.png` intermediates removed from the build directory (not for
  the repo). PASS

## Notes

- No GitHub repo created, no submission made, no transcripts bundled —
  build only, per task.
- The three source clips (`media-generation-*.mp4`), `concat.txt`, and
  `audio.py`/`audio.wav` remain in the build directory as working files;
  the repo to submit should hold `video.mp4`, `keyframes.jpg`, `main.py`,
  `README.md`, `LICENSE`, `AGENTS.md`, `verify.yml`, `BUILD_LOG.md`
  (and optionally `audio.py` as provenance).
