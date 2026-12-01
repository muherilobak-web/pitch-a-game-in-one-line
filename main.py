# pitch-a-game-in-one-line — main.py
# One-line game pitch for the make.fun bounty "Pitch a Game in One Line".
# Concept: "Last Boss Inn" — a retired final boss runs a bed-and-breakfast
# for the heroes who come to kill him, so the host must overcharge his
# would-be killers by day and survive them by night. The program is
# deliberately tiny: it just writes the finished pitch line to entry.txt
# in the grader's output directory, deterministically, with no network
# and no dependencies.

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

LINE = (
    "LAST BOSS INN: A retired final boss runs a bed-and-breakfast "
    "for the heroes who come to kill you. "
    "Overcharge them, then survive checkout."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
