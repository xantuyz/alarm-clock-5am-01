#!/usr/bin/env python3
"""Write the 5 A.M. alarm-clock text to entry.txt."""

import os
import sys
from pathlib import Path

# Candidates considered (alarm as debt collector for last night's optimism
# beat the texting-meta and consequence frames on surprise plus clarity):
# - "Texting because screaming into your dreams felt unprofessional."
# - "Hi, I am the consequence of a decision you made while fully conscious."
# - "Morning, I kept my promise, which is more than your bedtime did."
LINE = (
    "It's 5 in the morning and I'm here to collect on a promise "
    "made by a far more optimistic you."
)


def output_dir() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> int:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.endswith(".") and "\n" not in LINE
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    path = target / "entry.txt"
    path.write_text(LINE + "\n", encoding="utf-8")
    assert path.read_text(encoding="utf-8") == LINE + "\n"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
