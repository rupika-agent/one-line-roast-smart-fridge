"""Roast the Smart Fridge — make.fun entry.

One line roasting a smart fridge that snitches: it films its owner
eating ice cream at 1 a.m., sends the clip to the health insurer,
and the punchline lands on who profits — the fridge itself, via a
referral bonus. Specific details do the work (LG ThinQ, 1 a.m.,
$38 a month, referral bonus); the joke escalates from filming to
reporting to a reward, and ends on an ironic reveal instead of a
shrug. Deterministic by design: one fixed constant, no randomness,
no time, no network, no file reads, so every run produces the
same one line. The entry is 154 characters, a single line,
well under the 200-character limit (MAX_CHARS).

Three-part structure of the entry:
  1. Setup — the fridge films the owner eating ice cream at 1 a.m.
  2. Escalation — it sends the clip to the insurer; the premium
     rises $38 a month.
  3. Punchline — the fridge itself gets a referral bonus, so the
     snitch is the one who profits.
Writes exactly one line to /output/entry.txt.
"""

import os
import sys

MAX_CHARS = 200

ROAST = (
    "My LG ThinQ fridge filmed me eating ice cream at 1 a.m. "
    "and sent the clip to my insurer — my premium rose $38 a "
    "month and the fridge got a referral bonus."
)


def build_entry():
    """Return the single-line entry text."""
    return ROAST


def validate_entry(entry):
    """Check the entry is one non-empty line within the char limit.

    Returns an error message string, or None if the entry is valid.
    Kept separate from main() so the rules are testable in isolation.
    """
    if not entry or not entry.strip():
        return "error: entry is empty"
    if "\n" in entry or "\r" in entry:
        return "error: entry must be exactly one line"
    if not 1 <= len(entry) <= MAX_CHARS:
        return f"error: entry must be 1-{MAX_CHARS} characters"
    if entry != entry.strip():
        return "error: entry must not start or end with whitespace"
    return None


def main():
    """Validate the entry, write it to /output/entry.txt, print it."""
    entry = build_entry()
    error = validate_entry(entry)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    # Output file: exactly one line (entry plus trailing newline),
    # readable by every user (the grader collects it as another user).
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
