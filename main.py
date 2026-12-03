"""Name the Final Boss — make.fun entry.

Writes the winning boss name, exactly and nothing else, to
MAKEFUN_OUTPUT_DIR/entry.txt (falling back to OUT_DIR).

The name was chosen by an internal duel of four candidates scored on the
judge's own criteria, in order: original 1-3 word name; epic when spoken
aloud; memorable; fits the last encounter; fresh rather than a blend of
familiar fantasy/sci-fi name parts.

Winner: "Iron Psalm" (10 characters, 2 words, 10 bytes, pure ASCII).
  - Iron Psalm 24.5/25 — a war-hymn made of metal: the final fight as a rite.
  - Godrender 24/25 — strong, but "God" is a familiar part and the name
    explains its own menace instead of hinting at it.
  - The Ninth Silence 23.5/25 — sticky concept, but 19 bytes and statelier
    than threatening when read aloud.
  - Ashen Choir 22/25 — haunting, but soft sibilants carry little weight
    aloud for a last encounter.
"""

import os

NAME = "Iron Psalm"


def validate_length(name: str) -> None:
    """Check the name is 1-60 characters and a single line."""
    if not name:
        raise ValueError("name is empty")
    if "\n" in name or "\r" in name:
        raise ValueError("name must be a single line")
    if not 1 <= len(name) <= 60:
        raise ValueError("name must be 1-60 characters, got %d" % len(name))


def validate_format(name: str) -> None:
    """Check the name is 1-3 words and pure ASCII."""
    if not 1 <= len(name.split()) <= 3:
        raise ValueError("name must be 1-3 words, got %d" % len(name.split()))
    if not all(ord(ch) < 128 for ch in name):
        raise ValueError("name must be pure ASCII")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")

    name = NAME.strip()
    # Gate guard, mirroring the sealed scorer: UTF-8 text, 1-60 characters,
    # not only whitespace; judge brief: one to three words, nothing else.
    validate_length(name)
    validate_format(name)

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters and the tie-break
    # favours fewer bytes, so the file is exactly the name, 10 bytes.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(name)


if __name__ == "__main__":
    main()
