"""Produce the oversleeping excuse.

At 120 characters there is no room for a setup and a separate
punchline, so the denial and the absurd explanation have to share
one breath: the dream did the morning, the body believed the dream.
"""

from pathlib import Path

ENTRY = Path("/output/entry.txt")
CHARACTER_BUDGET = 120

# Revision: naming the dreamed steps (showered, dressed, left)
# makes the false memory concrete, and the shorter ending leaves
# the bureaucratic "filed it all as done" as the final beat.
TEXT = (
    "I didn't oversleep — I dreamed I'd showered, dressed, and left "
    "on time, so my body filed it all as done."
)


def emit() -> int:
    length = len(TEXT)
    if length > CHARACTER_BUDGET:
        raise SystemExit(f"entry too long: {length} > {CHARACTER_BUDGET}")
    ENTRY.parent.mkdir(parents=True, exist_ok=True)
    ENTRY.write_text(TEXT, encoding="utf-8")
    return length


if __name__ == "__main__":
    emit()
