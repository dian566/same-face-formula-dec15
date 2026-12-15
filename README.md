# One Formula, Same Face

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/dian566/same-face-formula-dec15/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/dian566/same-face-formula-dec15/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

This repo holds an entry for the make.fun bounty **One Formula, Same Face: A Reusable AI Image Recipe**: one formula, at most 1000 characters, that locks a named character's face, a style and a light across a set of AI images. Full brief at [make.fun](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631).

## The formula

> Paste verbatim; swap only [slots]. FACE LOCK: Mara Venn, 34, long oval face, cheekbones wider than jaw, eyes one eye-width apart, straight low brows, narrow straight nose, small mouth, full lower lip, freckles across nose, mole left of chin, dark centre-part hair behind ears, visible pores, no beauty filter. STYLE+LIGHT LOCK: 35mm film still, teal-amber palette, fine grain, soft key camera-left 45deg, warm 3200K practicals vs cool window fill, hair rim light, low contrast, lifted blacks. TEMPLATE: 'Mara Venn [FACE LOCK], [POSE: 3/4, chin level], [WARDROBE: rust jacket], [SCENE], [CAMERA: 50mm eye-level waist-up], [STYLE+LIGHT LOCK], same woman.' SCENES: 1 dawn bakery, holding tray; 2 rainy night bus stop, neon behind; 3 sunlit greenhouse, watering seedlings. CHECKLIST (all pass): mole left of chin? eyes one width apart? freckles+pores, no plastic skin? key camera-left, warm/cool split? teal-amber, no magenta creep? hands 5 fingers? Fail=regenerate; never edit locks.

The face lock names checkable geometry (eye spacing, brow line, mole placement) instead of adjectives, the light lock pins direction and colour temperature so separate runs match, and the checklist turns likeness drift, light mismatch and palette creep into yes/no questions. Only the bracketed slots change between scenes.

## How it runs

`main.py` is a small deterministic script. It validates the formula against the bounty gate (non-blank, at most 1000 characters, valid UTF-8) and the brief (both locks, slot template, three scenes in order, checklist present) and writes it to `/output/entry.txt`, byte-identical on every run. Nothing random, no clock, no network, no input.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [One Formula, Same Face](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
- **Prize:** $2 total, top 4 paid (1st place $0.79)
- **Entry fee:** free
- **Deadline:** 16 Dec 2026, 19:00 WIB (2026-12-16T12:00:00Z)
- **License:** MIT
