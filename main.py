"""The Funniest Lazy One-Liner (R3) — make.fun entry.

Writes a single lazy one-liner (under 200 characters) to entry.txt.
Standard library only. Honors MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
when the kit driver sets them, falling back to /input and /output.
"""

import os

# Final line, promoted from V1 (R3 jury round): V2 scored 71% total with K2
# 62% as the bottleneck and lost pairwise to V1 (-2) and V10 (-1). V1 wins
# on the callback "watch it work" — watching the watch work — a reversal
# (the smartwatch does the workout, I just watch) with a one-beat payoff.
LINE = "I outsourced my workouts to my smartwatch — it closes the rings now; I just watch it work."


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
