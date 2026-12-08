#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one diary sentence to /output/entry.txt and self-checks the gate:
exactly one sentence, 1-280 characters, not blank.
"""

import re
from pathlib import Path

ENTRY = "He says work without a reward is pointless, then spends all night grinding tasks that pay less than the battery he burns checking them."


def check_gate(text: str) -> None:
    stripped = text.strip()
    if not stripped:
        raise SystemExit("gate: entry is blank")
    if not 1 <= len(stripped) <= 280:
        raise SystemExit(f"gate: {len(stripped)} chars, must be 1-280")
    parts = [s for s in re.split(r"(?<=[.!?])\s+", stripped) if s]
    if len(parts) != 1:
        raise SystemExit(f"gate: {len(parts)} sentences, must be exactly 1")
    if not re.search(r"[.!?]$", stripped):
        raise SystemExit("gate: entry must end with sentence punctuation")


def main() -> None:
    check_gate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
