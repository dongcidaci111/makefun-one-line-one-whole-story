#!/usr/bin/env python3
"""One-sentence tiny story for the make.fun One Line, One Whole Story."""

STORY = "The night the lighthouse keeper retired, he left the lamp on for the ships he'd never met, and for the first time in forty years, he slept through the dark."

import os


def main():
    # The bounty asks for exactly one sentence, under 200 characters,
    # holding a complete tiny story: someone, something changing, an ending.
    assert STORY.count(".") == 1 and len(STORY) < 200
    print(STORY)
    # The judges compare entries via /output/entry.txt; locally the
    # harness points there with MAKEFUN_OUTPUT_DIR instead.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(STORY + "\n")

if __name__ == "__main__":
    main()
