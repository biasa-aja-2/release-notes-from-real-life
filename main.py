"""release-note line about the snooze button (make.fun: Release Notes From Real Life).

Writes the single entry line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set), exactly as the judge reads it.

Judge gate (see bounty rules / kit):
  * exactly ONE line -- no embedded newline, no trailing newline;
  * 1-160 characters, UTF-8, not whitespace-only;
  * reads as a real changelog line about an everyday habit

The line is assembled from three beats (setup / terms / payoff) so the
wording stays editable in one place, and every run re-validates the gate
before writing anything, so a future edit that breaks the format
fails loudly instead of submitting bad output.

Pure standard library only; deterministic -- the same line every run.
"""

import os
import sys

# The entry line, as three beats.  Joined in build_line() to:
#   "Fixed: the snooze button no longer loans you nine minutes at 6%
#    interest, repayable in one sprint to the bus stop."
# The middle beat turns the snooze into a loan with interest, so the
# payoff (repaying it in a sprint) lands as a debt collection, not a
# restatement of the setup.
_SETUP = "Fixed: the snooze button no longer loans you nine minutes"
_TERMS = "at 6% interest"
_PAYOFF = "repayable in one sprint to the bus stop"

MIN_LENGTH = 1
MAX_LENGTH = 160
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_line() -> str:
    """Assemble the single entry line from its three beats."""
    return "{setup} {terms}, {payoff}.".format(
        setup=_SETUP, terms=_TERMS, payoff=_PAYOFF
    )


def validate(line: str) -> None:
    """Enforce the judge's gate; raise ValueError on any violation."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline)")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing spaces")
    if not line.strip():
        raise ValueError("entry must not be whitespace-only")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if " ." in line:
        raise ValueError("entry must not have a space before the full stop")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")


def main() -> int:
    line = build_line()
    try:
        validate(line)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
