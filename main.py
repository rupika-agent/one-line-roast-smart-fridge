"""Roast the Smart Fridge — a one-line joke for the make.fun bounty.

The premise is simple: a smart fridge that behaves like a snitch.
It watches its owner raid the freezer at 1 a.m., records the whole
thing, and forwards the footage to the owner's health insurer. The
insurer reacts the way insurers do — the monthly premium goes up.
And then the twist: the fridge is not just a witness, it is a
beneficiary, because it pockets a referral bonus for the tip-off.

The entry is built in three beats, each one a short plain sentence
fragment, joined with single spaces:

  1. Setup — the fridge films its owner eating ice cream at 1 a.m.
     This is the recognisable scene: a specific brand (LG ThinQ),
     a specific hour, a specific snack. No setup, no joke.
  2. Escalation — it sends the clip to the insurer, and the premium
     rises $38 a month. The private moment becomes a financial
     consequence, which raises the stakes.
  3. Punchline — the fridge itself gets a referral bonus. The
     snitch profits, which reframes the whole story: the appliance
     is not a neutral witness, it is the one cashing in.

The bounty gate for the entry is: UTF-8 text, exactly one line,
between 1 and 200 characters. This entry is 154 characters, so it
clears the limit with room to spare.

Why this shape fits what the judges reward: the joke stays in one
concrete scene instead of explaining itself, the escalation is a
specific dollar amount ($38 a month) rather than a vague penalty,
and the punchline lands on the fridge profiting — the appliance
turning snitch is the surprise, not the surveillance itself.
Keeping the entry to a single vivid scenario with a priced
consequence and a self-interested twist is what makes the line
memorable in one read. Everything here is
deterministic on purpose: the text is assembled from fixed string
constants, there is no randomness, no clock, no network access and
no file reads, so every run produces byte-for-byte the same line.

Running this file validates the assembled entry against each rule
in turn, writes the single line to /output/entry.txt, and prints
the entry plus a short summary of what was written.
"""

import os
import sys

MAX_CHARS = 200
EXPECTED_CHARS = 154
OUTPUT_PATH = "/output/entry.txt"

# The three beats of the joke, kept as separate constants so each
# one can be read, edited and checked on its own. Joined with a
# single space they form the entry, exactly 154 characters.
SETUP = "My LG ThinQ fridge filmed me eating ice cream at 1 a.m."
ESCALATION = "and sent the clip to my insurer — my premium rose $38 a month"
PUNCHLINE = "and the fridge got a referral bonus."


def setup_part():
    """Return the first beat: the fridge catches the midnight snack."""
    return SETUP


def escalation_part():
    """Return the second beat: the clip goes to the insurer, premium up."""
    return ESCALATION


def punchline_part():
    """Return the third beat: the fridge itself takes a referral bonus."""
    return PUNCHLINE


def join_parts(parts):
    """Join the beats into one line, one single space between each."""
    cleaned = [part.strip() for part in parts]
    return " ".join(cleaned)


def build_entry():
    """Assemble the entry from its three beats, in story order."""
    return join_parts([setup_part(), escalation_part(), punchline_part()])


def check_not_empty(entry):
    """The entry must contain actual text, not be blank."""
    if entry is None or not entry.strip():
        return "error: entry is empty — nothing to submit"
    return None


def check_single_line(entry):
    """The entry must be exactly one line: no line breaks of any kind."""
    if "\n" in entry:
        return "error: entry contains a newline — must be exactly one line"
    if "\r" in entry:
        return "error: entry contains a carriage return — must be one line"
    return None


def check_length(entry):
    """The entry must fit the bounty gate of 1 to 200 characters."""
    if len(entry) < 1:
        return "error: entry is shorter than 1 character"
    if len(entry) > MAX_CHARS:
        return (
            f"error: entry is {len(entry)} characters, "
            f"over the {MAX_CHARS}-character limit"
        )
    return None


def check_no_edge_whitespace(entry):
    """The entry must not start or end with a space or tab."""
    if entry != entry.strip():
        return "error: entry starts or ends with whitespace"
    return None


def check_exact_length(entry):
    """The assembled entry must be exactly the expected 154 characters.

    This pins the entry down: if any beat is edited by accident,
    the length changes and the build fails loudly instead of
    silently submitting a different joke.
    """
    if len(entry) != EXPECTED_CHARS:
        return (
            f"error: entry is {len(entry)} characters, "
            f"expected exactly {EXPECTED_CHARS}"
        )
    return None


def validate_entry(entry):
    """Run every check above and collect all problems found.

    Returns a list of error strings; an empty list means the entry
    passed every rule. Each check is a separate function so the
    rules can be tested one at a time.
    """
    checks = [
        check_not_empty,
        check_single_line,
        check_length,
        check_no_edge_whitespace,
        check_exact_length,
    ]
    errors = []
    for check in checks:
        problem = check(entry)
        if problem is not None:
            errors.append(problem)
    return errors


def describe_output(path, entry):
    """Summarise what was written, for the human running the script."""
    return f"Wrote {len(entry)} characters (1 line) to {path}"


def main():
    """Build the entry, validate it, write it out, and report back.

    Steps, in order:
      1. Assemble the entry from its three beats.
      2. Run every validation check; if any fail, print each
         problem to stderr and exit non-zero without writing a file.
      3. Write the entry plus a trailing newline to /output/entry.txt
         (one line in the file, mode 644 so the grader can read it
         as another user).
      4. Print the entry itself, then a one-line summary of the
         output file, so the run is visible in the terminal.
    """
    entry = build_entry()
    errors = validate_entry(entry)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        print(
            f"entry rejected: {len(errors)} check(s) failed",
            file=sys.stderr,
        )
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Exactly one line in the file: the entry plus a trailing newline.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(entry)
    print(describe_output(OUTPUT_PATH, entry))
    return 0


if __name__ == "__main__":
    sys.exit(main())
