#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life.

Writes exactly one loading-screen tip (a single sentence, at most
25 words) about surviving adult life to /output/entry.txt and
prints it to stdout.
"""

from pathlib import Path


def scene() -> str:
    """The familiar adult-life scene: laundry postponed again, late."""
    return "Pressing 'laundry tomorrow' at 11:47 for the ninth night"


def twist() -> str:
    """The fake-helpful loading-screen twist on that scene."""
    return (
        "unlocks the Chair, now legally your second wardrobe "
        "and emotional support furniture"
    )


def build_tip() -> str:
    """Assemble the single-sentence tip from scene and twist."""
    tip = f"Tip: {scene()} {twist()}."
    words = tip.split()
    assert len(words) <= 25, f"tip is {len(words)} words, over the 25-word limit"
    assert tip.count(".") == 1, "tip must be exactly one sentence"
    return tip


def write_entry(tip: str) -> Path:
    """Write the tip to /output/entry.txt, falling back to ./output."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(tip + "\n", encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(tip + "\n", encoding="utf-8")
    return target


def main() -> None:
    tip = build_tip()
    write_entry(tip)
    print(tip)


if __name__ == "__main__":
    main()
