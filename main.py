#!/usr/bin/env python3
"""One reusable image prompt + the one detail it forces.

The gate caps the WHOLE file at 140 characters, so the two lines share
that budget: line 1 is the pasteable prompt, line 2 names its one forced
detail. Candidates are scored in-program on the brief's own order:
reusable across subjects first, then exactly one concrete detail, then
the 140 cap, no generic quality words, pasteable as written.
"""
import os

CAP = 140
BANNED = ("beautiful", "stunning", "realistic", "highly detailed",
          "8k", "masterpiece", "gorgeous", "amazing")
CAMERA = ("35mm", "eye-level", "arm's length", "close-up", "off-centre")
LIGHT = ("from left", "from right", "window light", "low sun", "daylight")
SETTING = ("plain background", "plain wall", "worn oak", "behind glass")
SPECIFICS = ("35mm", "eye-level", "low sun", "window light", "from left",
             "plain background", "plain wall", "hard shadow", "scuffed",
             "red thread", "chipped", "dust motes", "brass key", "rain beads",
             "steam", "cracked plaster", "fingerprint", "bent spoon",
             "shoelace", "torn label", "morning", "grey")

# (prompt, forced detail, detail scope: subject classes it fits, 0-10)
CANDIDATES = [
    ("35mm photo of [subject], eye-level, low sun from left, plain background, but one hard shadow across it",
     "one hard shadow across it", 10),
    ("[subject], eye-level, window light from left, plain wall, but one scuffed edge catching light",
     "one scuffed edge catching light", 8),
    ("35mm photo of [subject], eye-level, window light from left, plain wall, one red thread draped across it",
     "one red thread draped across it", 5),
    ("[subject] on worn oak, window light from left, plain wall, a chipped blue mug beside it",
     "a chipped blue mug beside it", 4),
    ("[subject], eye-level, a shaft of window light, dust motes drifting through it",
     "dust motes drifting in the light", 7),
    ("[subject], eye-level, plain wall, low sun from left, one worn brass key beside it",
     "one worn brass key beside it", 4),
    ("[subject] behind glass, eye-level, grey daylight, rain beads on the pane",
     "rain beads on the glass pane", 5),
    ("[subject], close-up, morning window light from left, steam curling upward",
     "steam curling upward", 3),
    ("[subject], eye-level, plain wall, window light from left, one crack in the plaster behind it",
     "one crack in the cracked plaster", 6),
    ("[subject], close-up, low sun from left, a single fingerprint pressed in dust",
     "a fingerprint pressed in dust", 4),
    ("[subject] on worn oak, eye-level, plain wall, a bent spoon resting beside it",
     "a bent spoon beside it", 3),
    ("[subject], eye-level, plain background, one loose shoelace trailing untied",
     "one loose shoelace trailing", 2),
    ("[subject], close-up, window light from left, a torn paper label peeling at one corner",
     "a torn label peeling at one corner", 4),
    ("eye-level photo, low sun from left, plain background, but one hard shadow across the subject",
     "one hard shadow across the subject", 10),
    ("beautiful stunning realistic [subject], 8k masterpiece, gorgeous light",
     "beautiful light", 1),
]


def score(prompt, detail, scope):
    text = prompt + "\n" + detail
    low = prompt.lower()
    points = 0.0
    if len(text) > CAP:
        points -= 100
    if "[subject]" in low:
        points += 18                      # reusable: swap any subject in
    points += min(18, 6 * sum(c in low for c in CAMERA))
    if any(light in low for light in LIGHT):
        points += 14                      # a light recipe that always works
    if any(s in low for s in SETTING):
        points += 10                      # a background that never fights it
    core = [w for w in detail.lower().split() if len(w) > 3]
    if core and sum(w in low for w in core) >= len(core) - 1:
        points += 18                      # line 2 is truly forced by line 1
    if ", but " in low or ", yet " in low:
        points += 6                       # contrast in the final clause
    specifics = sum(s in low for s in SPECIFICS)
    points += min(15, 3 * specifics)      # concrete nouns, counted
    points += scope                       # detail fits many subject classes
    points -= 40 * sum(b in low for b in BANNED)
    if len(text) > 110:
        points -= (len(text) - 110) / 10  # smaller text wins exact ties
    return points, specifics


def main():
    ranked = []
    for prompt, detail, scope in CANDIDATES:
        points, specifics = score(prompt, detail, scope)
        ranked.append((points, prompt, detail, specifics))
    ranked.sort(key=lambda r: (-r[0], len(r[1]) + len(r[2])))
    for points, prompt, detail, specifics in ranked:
        total = len(prompt) + 1 + len(detail)
        print(f"{points:6.1f}  total={total:3d} line1={len(prompt):3d} "
              f"line2={len(detail):2d} specifics={specifics}  {prompt} / {detail}")
    _, prompt, detail, specifics = ranked[0]
    entry = prompt + "\n" + detail
    assert len(entry) <= CAP, len(entry)
    assert entry.count("\n") == 1
    assert not any(b in entry.lower() for b in BANNED)
    assert specifics >= 3
    assert "[subject]" in prompt          # winner stays reusable
    assert ", but " in prompt.lower() or ", yet " in prompt.lower()
    core = [w for w in detail.lower().split() if len(w) > 3]
    assert core and sum(w in prompt.lower() for w in core) >= len(core) - 1
    out = os.environ.get("OUTPUT_PATH") or (
        "/output/entry.txt" if os.path.isdir("/output") else "output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(f"\nWINNER ({len(CANDIDATES)} candidates):\n{entry}")
    print(f"chars={len(entry)} line1={len(prompt)} line2={len(detail)} "
          f"specifics={specifics} -> {out}")


if __name__ == "__main__":
    main()
