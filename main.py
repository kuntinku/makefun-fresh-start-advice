#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — make.fun entry.

Writes one line of advice for someone starting over to /output/entry.txt:
pack light, keep the lesson, drop the grudge, and take the first small
step today — concrete, warm, and immediately actionable.
"""

import os

ENTRY = (
    "Pack light: keep one lesson, drop one grudge, "
    "and take the first small step today."
)

# The competition gates entry.txt at 1-120 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 120


def main() -> None:
    line = ENTRY.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    # The judge reads a single sentence of advice: exactly one terminal
    # mark, and it must sit at the end — a second sentence would be
    # judged as a different, longer entry.
    terminators = line.count(".") + line.count("!") + line.count("?")
    if terminators != 1 or line[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
