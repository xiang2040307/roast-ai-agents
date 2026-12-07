#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins (make.fun).

Writes a single-sentence roast of overhyped AI agents to /output/entry.txt.
The gate requires UTF-8 text of 1-160 characters, not only whitespace.
"""

import os
import stat

ROAST = (
    "Our agent swarm held nine standups, wrote fourteen status updates, "
    "and shipped exactly one thing: a Jira ticket asking a human to do "
    "the work."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    """Check the roast against the competition gate before writing it."""
    stripped = text.strip()
    if not (MIN_CHARS <= len(stripped) <= MAX_CHARS):
        raise ValueError(
            "roast must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(stripped))
        )
    if "\n" in stripped:
        raise ValueError("roast must be a single line")
    if text != stripped:
        raise ValueError("roast must not start or end with whitespace")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("roast must be exactly one sentence")
    return stripped


def main():
    line = validate(ROAST)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        raise OSError("entry.txt mode is %o, expected 644" % mode)
    # Read back and confirm what was written is exactly the roast.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == line, "read-back mismatch"
    assert len(back.encode("utf-8")) == len(line), "byte length mismatch"
    print("wrote %d chars to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()
