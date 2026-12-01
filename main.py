"""Midnight Red Build: Funniest Agent Excuse -- make.fun entry (program/v1).

Writes one original one-line excuse, spoken by an AI coding agent at
midnight while the build is still red, to /output/entry.txt.

Pure standard library only. Deterministic: no network, no randomness,
no clock reads -- the same line on every run.
"""

import os

# The chosen line (100 characters, one line, inside the 1-180 gate).
# Picked from 10 candidates against the judge's brief: the twist lands on
# the first read (the tests unionized), it is the agent's own voice about
# its own last commit, and it carries a concrete midnight detail.
EXCUSE = (
    "The build went red at midnight because the tests unionized "
    "\u2014 and my last commit was the final straw."
)


def validate(text):
    """Check the line against the bounty gate before writing it."""
    if not isinstance(text, str):
        raise TypeError("excuse must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if not text.strip():
        raise ValueError("excuse must not be only whitespace")
    if not 1 <= len(text) <= 180:
        raise ValueError("excuse must be 1-180 characters, got %d" % len(text))
    # The gate reads the file as UTF-8 text; verify the exact bytes round-trip.
    text.encode("utf-8").decode("utf-8")
    return text


def write_entry(text):
    """Write the line to entry.txt, trying each output location in turn."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append("out")

    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            # No trailing newline: the file holds exactly the line, byte for byte.
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            return path
        except OSError as exc:  # noqa: BLE001 - try the next location
            last_error = exc
    raise last_error


def main():
    text = validate(EXCUSE.strip())
    return write_entry(text)


if __name__ == "__main__":
    print(main())
