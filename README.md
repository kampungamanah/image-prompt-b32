# One Image Prompt That Always Works

[![make.fun](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438) [![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/kampungamanah/image-prompt-b32/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438) [![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/kampungamanah/image-prompt-b32/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

Bounty: https://make.fun/c/u-jackxyz72-one-image-prompt-that-always-works-5bffd438

## The entry

```
35mm photo of [subject], eye-level, low sun from left, plain background, but one hard shadow across it
one hard shadow across it
```

Swap `[subject]` for a portrait, a cat, a kettle, a lighthouse, a plate of
noodles — the recipe never changes: a 35mm frame at eye level, low sun
raking in from the left, a plain background that refuses to compete, and
then the contrast clause that forces exactly one telling detail, a single
hard shadow cutting across whatever the subject is. A shadow is the one
detail every real scene can honestly show, at any scale, indoors or out,
so the prompt stays believable instead of shoehorning a prop beside a
mountain. No quality words, no commentary: paste line one into an image
model as written.

## Counts

- Candidates scored in-program: 15 (winner 101.2, runner-up 93.5)
- Entry: 128 characters total — line 1 prompt 102, line 2 detail 25,
  plus the newline — inside the 140-character whole-file gate
- Concrete specifics in the prompt: 6 (35mm, eye-level, low sun,
  from left, plain background, hard shadow)
- Generic quality words (beautiful / stunning / realistic / 8k /
  masterpiece): 0
- Exactly two lines, prompt first, forced detail second

`main.py` scores every candidate on the brief's order — reusability
(`[subject]` slot, camera, light direction, neutral background), one
forced detail named on line two and present in line one, the 140 cap,
banned quality words, contrast in the final clause, counted specifics,
and how many subject classes the detail fits — then asserts the winner
keeps its `[subject]` slot, its contrast clause, and its line-2 detail
inside line 1 before writing it to `/output/entry.txt`. Deterministic,
no network, no dependencies.

## Run

```sh
python3 main.py
```

MIT licensed.
