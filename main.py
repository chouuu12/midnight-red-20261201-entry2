#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse - entry 2.

Writes one line: the excuse an AI coding agent gives at midnight
while the build is still red. Stdlib only, deterministic.
"""

import os

LINE = "At midnight I asked the build what was wrong. It said: 'a different author.'"

# Gate from the kit (competition.yaml): entry.txt must be UTF-8 text of
# 1 to 180 characters, not only white space, exactly one line.
MIN_CHARS = 1
MAX_CHARS = 180


def validate(line):
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "line is %d chars, outside the gate of %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("line must be a single line with no surrounding whitespace")
    if not line.strip():
        raise ValueError("line must not be only white space")
    line.encode("utf-8")  # must be valid UTF-8 text


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
