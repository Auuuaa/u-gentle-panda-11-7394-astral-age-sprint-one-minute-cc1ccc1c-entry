# Astral Age Sprint: One Minute of Star Magic

[![Astral Age Sprint](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/competitions/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Auuuaa/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c-entry/rank.svg)](https://make.fun/competitions/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Auuuaa/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c-entry/reward.svg)](https://make.fun/competitions/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 45-second vertical (720x1280) fantasy serial pilot: **one hooded traveller,
one glowing orb, one minute of star magic.**

Shot by shot, all visuals and audio are original — drawn and synthesized
locally, no borrowed footage, music, characters, real people, logos or brands:

1. The traveller stands on a ridge under a purple-and-orange 80s nebula sky.
2. Close-up: the orb flares, mist drifts, starlight in the hood's shadow.
3. The traveller walks toward a ring of light — a portal on the horizon.
4. Dawn breaks over the same ridge; the orb burns brightest of all.

## How it was made

- `gen/render_frames.py` — draws every frame with Python PIL (vector-style:
  one shared traveller-drawing function, so the character is consistent by
  construction; stars twinkle, the orb pulses, the camera slow-pans).
- `video.mp4` — frames assembled with ffmpeg (libx264, yuv420p) plus an
  original ambient pad chord synthesized with ffmpeg `aevalsrc` (layered
  sines, no borrowed music).
- `keyframes.jpg` — 4x2 contact sheet of 8 stills taken from the video with
  the exact commands from the competition RULES.
- `main.ts` — the judged program: copies `keyframes.jpg` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (Node 22 stdlib only).

## Referral

- make.fun referral code: `j8zsssgk`
