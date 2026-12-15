#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "One Formula, Same Face".

One reusable AI image formula, at most 1000 characters, that locks
three things at once: the face of one named character (Mara Venn,
with concrete checkable features), the style (35mm film still,
teal-and-amber, fine grain) and the light (soft key camera-left,
warm practicals against cool window fill). It carries a prompt
template with named slots and defaults, the same character written
into three different scenes, and a pass/fail quality checklist.
Written to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
"""

from pathlib import Path

ENTRY = (
    "Paste verbatim; swap only [slots]. "
    "FACE LOCK: Mara Venn, 34, long oval face, cheekbones wider than jaw, "
    "eyes one eye-width apart, straight low brows, narrow straight nose, "
    "small mouth, full lower lip, freckles across nose, mole left of "
    "chin, dark centre-part hair behind ears, visible pores, no beauty "
    "filter. "
    "STYLE+LIGHT LOCK: 35mm film still, teal-amber palette, fine grain, "
    "soft key camera-left 45deg, warm 3200K practicals vs cool window "
    "fill, hair rim light, low contrast, lifted blacks. "
    "TEMPLATE: 'Mara Venn [FACE LOCK], [POSE: 3/4, chin level], "
    "[WARDROBE: rust jacket], [SCENE], [CAMERA: 50mm eye-level waist-up], "
    "[STYLE+LIGHT LOCK], same woman.' "
    "SCENES: 1 dawn bakery, holding tray; 2 rainy night bus stop, neon "
    "behind; 3 sunlit greenhouse, watering seedlings. "
    "CHECKLIST (all pass): mole left of chin? eyes one width apart? "
    "freckles+pores, no plastic skin? key camera-left, warm/cool split? "
    "teal-amber, no magenta creep? hands 5 fingers? Fail=regenerate; "
    "never edit locks."
)
OUT_FILE = Path("/output/entry.txt")
LIMIT = 1000  # the bounty gate: UTF-8 text of 1 to 1000 characters


REQUIRED = (
    # the three locks, named so a stranger can repeat them
    "FACE LOCK", "Mara Venn", "mole left of chin",
    "eyes one eye-width apart", "straight low brows",
    "STYLE+LIGHT LOCK", "35mm film still", "teal-amber",
    "key camera-left", "3200K",
    # the template with named slots and defaults
    "TEMPLATE:", "[POSE:", "[WARDROBE:", "[SCENE]", "[CAMERA:",
    # the same character in three scenes
    "SCENES:", "1 dawn bakery", "2 rainy night", "3 sunlit greenhouse",
    # a runnable pass/fail checklist
    "CHECKLIST", "no plastic skin", "magenta creep", "hands 5 fingers",
    "regenerate",
)


def check(text: str) -> str:
    """Refuse anything the gate or the brief would reject.

    The gate wants UTF-8 text of 1 to 1000 characters, not only
    white space; the brief wants one formula locking face, style
    and light, a slot template, three scenes and a checklist, so
    also refuse padding and any missing lock, slot, scene or check.
    """
    if not text.strip() or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if "  " in text:
        raise ValueError("entry must not waste characters on double spaces")
    missing = [part for part in REQUIRED if part not in text]
    if missing:
        raise ValueError(f"entry lost required parts: {missing}")
    scenes = [text.find(mark) for mark in ("1 dawn", "2 rainy", "3 sunlit")]
    if scenes != sorted(scenes):
        raise ValueError("the three scenes must stay in order")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    return text


def main() -> int:
    text = check(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(text, encoding="utf-8")
    print(text)
    print(f"({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
