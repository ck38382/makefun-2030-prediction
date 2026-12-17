"""Funniest 2030 Prediction in One Line — make.fun entry.

Writes one wholesome, believable one-line prediction about 2030
(at most 160 characters) to entry.txt in the output directory.

The line bets on a small, plausible slice of 2030 domestic life:
smart appliances that have quietly joined the family group chat.
"""

import os
import sys

LINE = (
    "In 2030, your fridge will quietly judge your midnight snack, "
    "then post the evidence in the family group chat."
)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "."


def main() -> None:
    assert 1 <= len(LINE) <= 160
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
