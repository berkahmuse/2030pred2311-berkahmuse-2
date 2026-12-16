"""The Funniest 2030 Prediction in One Line — entry for @berkahmuse-2.

Angle: the smart fridge as a household negotiator.

Why this line works, beat by beat:

1. Setup (plausible 2030 tech): a fridge that orders groceries for the
   household is a believable near-future appliance, so the prediction
   reads as realistic rather than random.
2. Reversal: the fridge is not a passive box but a witness — it saw
   the midnight cake, which turns a kitchen gadget into a character
   with receipts.
3. Escalation: the owner has receipts too — the salad the fridge
   ordered unasked — so the conflict is two-sided, not one-sided.
4. Punchline: neither side backs down. The grand future arrives as a
   petty, very human standoff over cake versus salad, which is the
   wholesome joke the one line is built around.

Gate contract honoured below: exactly one line, 1-160 characters,
written verbatim (no trailing newline) to ``entry.txt`` under
``OUTPUT_DIR`` (default ``/output``).
"""

import os
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 160
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

LINE = (
    "By 2030, I'll be negotiating with my fridge at midnight: "
    "it saw the cake, I saw the salad it ordered, and neither "
    "of us is backing down."
)


def validate_line(line: str) -> str:
    """Enforce the competition gate explicitly, before anything is written.

    Checks, in order:
    - the value really is a string;
    - it is not blank and carries no leading/trailing whitespace, so
      the character count the gate sees is the count we checked;
    - its length is inside the 1-160 character window;
    - it is a single line (no newline or carriage return anywhere);
    - it contains no other control characters;
    - it encodes cleanly as UTF-8, which is what the gate reads.

    Returns the line unchanged on success; raises ``ValueError`` with
    a specific reason on the first failed check.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in line):
        raise ValueError("entry must not contain control characters")
    line.encode("utf-8")  # gate reads UTF-8; fail here, not at grading
    return line


def output_path() -> Path:
    """Resolve where the gate expects the entry file."""
    output_dir = os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return Path(output_dir) / OUTPUT_FILENAME


def write_entry(line: str, target: Path) -> Path:
    """Validate, then write the line verbatim with no trailing newline.

    Writing the exact validated string (and nothing else) keeps the
    output byte-identical across runs, which the gate can rely on.
    """
    validated = validate_line(line)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(validated, encoding="utf-8")
    return target


def main() -> None:
    write_entry(LINE, output_path())


if __name__ == "__main__":
    main()
