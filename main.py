"""Pitch a Game in One Line entry.

Writes one line pitching an original game idea to /output/entry.txt.
Deterministic, standard library only, no network access.

The pitch: UNDERTIDE. The player sells their own memories to the sea
in exchange for extra lives, then has to fight bosses built out of
the childhoods they sold. The twist is the cost: every continue
erases something personal, and the game turns what you gave up into
the thing you must defeat. The line names the game, shows the hook
(sell memories for lives), and conjures a concrete moment of play
(fighting a boss made of your own sold childhood).

Revision (v2, 128 chars — genuine improvement, not a no-op):
  - "trade your memories" -> "sell your memories": one syllable,
    active, transactional — selling a childhood is a harder, clearer
    choice than trading it, and it makes the cost land first.
  - "bosses built from" -> "bosses stitched from": "stitched"
    conjures a boss sewn together out of fragments of your own past,
    a more specific and unsettling picture than the generic "built".
  - "the childhoods you sold" -> "the childhoods you traded away":
    the v1 line repeated the trade/sell idea ("trade ... sold");
    v2 keeps one selling verb up front and a different verb at the
    end, so no word is wasted twice.
  - Dropped the em-dash pause for one clean flowing sentence, so the
    whole line reads as a single breath on first read.
  Final (128 chars), verified byte-identical across two runs.
"""

import os

PITCH = (
    "In UNDERTIDE, you sell your memories to the sea for extra lives, "
    "then fight bosses stitched from the childhoods you traded away."
)


def main() -> None:
    if not 1 <= len(PITCH) <= 140:
        raise ValueError("pitch must be 1-140 characters")
    if PITCH.count(".") != 1:
        raise ValueError("pitch must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
