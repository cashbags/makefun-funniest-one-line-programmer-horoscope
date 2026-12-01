"""Funniest One-Line Programmer Horoscope — entry program.

Writes a single line to <output>/entry.txt: a Gemini horoscope for a
programmer. One line, 125 characters, no trailing newline.

Usage:
    python3 main.py [<output-dir>]

The output directory defaults to $MAKEFUN_OUTPUT_DIR, then /output.
The program is deterministic: every run writes the same bytes.
"""

import os
import sys

LINE = (
    "Gemini: the stars say today you will finally understand the "
    "codebase, just in time for the reorg to move you to another team."
)


def output_dir(argv):
    """Resolve the output directory: argv, env, then /output."""
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def verify(path):
    """Read the artifact back and fail loudly if it breaks the gate.

    The gate requires UTF-8 text of 1 to 159 characters, not only
    whitespace, in a single line. A silent bad write would score 0
    and never reach the judge, so check it here instead.
    """
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    if not 1 <= len(text) <= 159:
        raise ValueError("entry.txt is %d characters, gate needs 1-159" % len(text))
    if not text.strip():
        raise ValueError("entry.txt is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry.txt must be one line")
    if text != text.strip():
        raise ValueError("entry.txt must have no leading or trailing whitespace")
    return len(text)


def main(argv):
    directory = output_dir(argv)
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    verify(path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
