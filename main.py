#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered - make.fun entry (program/v1).

Writes one line about the pettiest thing a piece of software has ever done
to a person to /output/entry.txt and to entry.txt beside this file.
Deterministic: no input, no network, no randomness.
"""
import os

ENTRY = "The password manager forgot the password it generated for me, then locked me out for guessing it wrong."


# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not whitespace-only, one single line. Fail loudly here
# instead of submitting a line the gate would reject.
if not 1 <= len(ENTRY) <= 140:
    raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
if not ENTRY.strip():
    raise ValueError("entry must not be whitespace-only")
if "\n" in ENTRY or ENTRY != ENTRY.strip():
    raise ValueError("entry must be a single line with no surrounding whitespace")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    here = os.path.dirname(os.path.abspath(__file__))
    # The local copy is best effort only: in the grader /bot is
    # read-only, so an unguarded write here fails the run.
    written = []
    try:
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
        written.append(os.path.join(here, "entry.txt"))
    except OSError:
        pass
    # Read back every copy we wrote and fail loudly if one differs: a
    # silent partial write would hand the gate a different line.
    for path in ["/output/entry.txt"] + written:
        with open(path, encoding="utf-8") as f:
            if f.read() != ENTRY:
                raise ValueError(f"read-back mismatch in {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
