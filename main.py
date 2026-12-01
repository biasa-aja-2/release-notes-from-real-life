"""release-note line about the snooze button (make.fun: Release Notes From Real Life).

Writes the single entry line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set), exactly as the judge reads it.

Judge gate (see bounty rules / kit):
  * exactly ONE line -- no embedded newline, no trailing newline;
  * 1-160 characters, UTF-8, not whitespace-only;
  * reads as a real changelog line about an everyday habit

The line is assembled from two beats (setup / twist) so the wording
stays editable in one place, and every run re-validates the gate
before writing anything, so a future edit that breaks the format
fails loudly instead of submitting bad output.

Pure standard library only; deterministic -- the same line every run.
"""

import os
import sys

# The entry line, as two beats.  Joined in build_line() to:
#   "Fixed: the snooze button no longer loans you nine minutes you will repay with a sprint to the bus stop."
_SETUP = "Fixed: the snooze button no longer loans you nine minutes"
_TWIST = "you will repay with a sprint to the bus stop"

MAX_LENGTH = 160
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_line() -> str:
    """Assemble the single entry line from its two beats."""
    return "{setup} {twist}.".format(setup=_SETUP, twist=_TWIST)


def validate(line: str) -> None:
    """Enforce the judge's gate; raise ValueError on any violation."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline)")
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be 1-{MAX_LENGTH} characters, got {len(line)}"
        )
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing spaces")
    if not line.strip():
        raise ValueError("entry must not be whitespace-only")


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
