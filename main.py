#!/usr/bin/env python3
"""Write one original one-liner about daily life with AI assistants."""

from pathlib import Path

LINE = (
    "I asked my AI to draft a polite 'per my last email'; it returned "
    "three versions: firm, firmer, and legally distinct from a threat."
)


def main() -> None:
    # Self-check against the gate: one line, 1-140 characters, not blank.
    assert LINE.strip() and "\n" not in LINE and len(LINE) <= 140
    payload = LINE + "\n"
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(payload, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
