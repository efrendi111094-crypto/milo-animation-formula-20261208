#!/usr/bin/env python3
"""make.fun entry: writes the entry text to /output/entry.txt.

Deterministic, standard library only. No network, no input, no randomness.
Fails loudly if the text breaks the competition's character limit.
"""

import os
import sys

ENTRY_TEXT = "CHARACTER LOCK (paste verbatim in every scene prompt): 'Milo, a small orange tabby cat with big amber eyes, cream belly, red scarf, same proportions, 3D Pixar-style, soft fur.' STYLE LOCK: rainy night, teal-blue streets, warm amber lantern glow, cinematic 24fps, shallow depth of field. SOUND LOCK: steady rain ambience + low lantern hum under every scene; gentle piano, no dialogue, cat meow only on cue. WORKFLOW: 1) list scenes; 2) keyframe per scene with lock lines; 3) image-to-video 5s clips; 4) upscale, grade teal/amber; 5) cut on beat. TOOLS: Midjourney v6 --ar 16:9 --style raw, Runway Gen-4, Topaz, DaVinci Resolve. SCENES: 1) Milo alone on a rainy street, lantern dark; 2) Milo finds the glowing lantern, light spills; 3) Milo watches the lantern light the street, rain sparkles; 4) Milo carries it home, glow follows; 5) lantern hung by the window, Milo asleep beneath it. End every scene on the same lantern-glow close-up."

MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY_TEXT
    if not text.strip():
        print("ERROR: entry text is empty", file=sys.stderr)
        return 1
    for section in ("CHARACTER LOCK", "STYLE LOCK", "SOUND LOCK", "WORKFLOW", "TOOLS", "SCENES"):
        if section not in text:
            print(f"ERROR: entry is missing the {section} section", file=sys.stderr)
            return 1
    # Scene-locked means exactly 5 numbered scenes, in order, each naming Milo.
    scenes = text.split("SCENES:", 1)[1]
    for n in ("1)", "2)", "3)", "4)", "5)"):
        if n not in scenes:
            print(f"ERROR: scene {n} missing from the SCENES block", file=sys.stderr)
            return 1
    if scenes.count("Milo") < 5:
        print("ERROR: every scene must name Milo (character lock)", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"ERROR: entry is {len(text)} characters, over the limit of {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
