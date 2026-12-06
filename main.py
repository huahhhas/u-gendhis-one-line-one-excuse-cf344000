"""One Line, One Excuse — entry program.

Writes a single funny sentence, an excuse for a game studio that delayed
its biggest game yet again, to /output/entry.txt (or $ENTRY_OUTPUT).
Pure Python standard library, deterministic: the same line every run.
"""

import os

# Why this line: the joke is one absurd step past a real dev detail —
# NPCs reading patch notes — told in the flat voice of a studio status
# update that is quietly falling apart.
ENTRY = (
    "We found the bug: every NPC in the game unionized after reading "
    "the patch notes, and they refuse to fight the player until we fix "
    "their working conditions."
)


def main():
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    write_entry(out_path)


def write_entry(path):
    # Gate guard: the entry must be exactly one line of 1-200 characters,
    # valid UTF-8, and nothing but whitespace-free text.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8")  # raises if not valid UTF-8
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
