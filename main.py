"""The Funniest 2030 Prediction in One Line — entry for @berkahmuse-2.

Angle: the smart fridge as a household negotiator. By 2030 the fridge
that orders groceries will also keep receipts on midnight snacks, and
the most futuristic argument in the house will be a very ordinary
standoff over cake versus salad. One line, wholesome, inside the
1-160 character gate.
"""

import os
from pathlib import Path

LINE = (
    "By 2030, I'll be negotiating with my fridge at midnight: "
    "it saw the cake, I saw the salad it ordered, and neither "
    "of us is backing down."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError("entry must be 1-160 non-blank characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be one line")
    LINE.encode("utf-8")  # gate reads UTF-8; fail here, not at grading
    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
