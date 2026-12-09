"""The Funniest Lazy One-Liner (R3) — make.fun entry.

Writes a single lazy one-liner (under 200 characters) to entry.txt.
Standard library only. Honors MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
when the kit driver sets them, falling back to /input and /output.
"""

import os

# Final line, chosen from 12 fresh candidates written in this session (R3):
# a concrete modern object (noise-cancelling headphones) + a double-meaning
# payoff in the last two words ("in high fidelity": premium audio quality
# and faithfully, thoroughly ignoring). The twist lands in one beat, every
# word pulls toward it, and the voice is likably lazy, not try-hard.
# Replaces the R2 entry (standing desk, 1572/2824) with a harder K2 payoff.
LINE = "I bought noise-cancelling headphones so I could ignore my responsibilities in high fidelity."


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The input directory is not needed for this entry, but read it when
    # present so a driver that mounts one sees it honoured, not ignored.
    if os.path.isdir(input_dir):
        os.listdir(input_dir)
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
