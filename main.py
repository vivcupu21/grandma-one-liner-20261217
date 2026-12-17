"""Grandma's Funniest One-Liner entry.

The line (stored in line.txt, 108 characters):

    Dear, I pray for the lady who cheats at bingo every night.
    Specifically that she loses. Badly. Love, Grandma

Why this one: it opens like a sweet, churchgoing grandma text, then
the prayer turns out to be pure bingo-hall spite, and the one-word
"Badly." lands the extra beat before the sign-off every grandma adds
to a text. One read, no setup to explain, and it sounds like her.

This program copies that stored line to entry.txt in the output
directory the grader provides ($MAKEFUN_OUTPUT_DIR, else /output).
Standard library only; no network; deterministic output.
"""

import os
from pathlib import Path

# Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
# not only white space. The stored line is checked against that gate
# before anything is written, so a bad edit fails loudly here instead
# of silently producing an invalid entry.
MIN_CHARS = 1
MAX_CHARS = 120


def load_line(source: Path) -> str:
    text = source.read_text(encoding="utf-8")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    line = text.strip()
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-120")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    return line


def main() -> None:
    here = Path(__file__).resolve().parent
    line = load_line(here / "line.txt")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write raw UTF-8 bytes with no trailing newline so the file is
    # exactly the 108-character line, byte-identical on every run.
    (out_dir / "entry.txt").write_bytes(line.encode("utf-8"))


if __name__ == "__main__":
    main()
