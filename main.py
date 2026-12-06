"""One Line, One Excuse: Game Delay — make.fun one-line entry.

Writes one sentence — a game studio's excuse for delaying its
biggest game yet again — to /output/entry.txt (or ./output/entry.txt
when /output is not writable).

Python 3 standard library only. Fully deterministic.
"""

from __future__ import annotations

import os

# Candidates drafted for this brief (one sentence, at most 200
# characters, each a different excuse); the winner was picked for
# being funny and credible in a single breath, with no explanation
# needed:
# 1. "We're delaying because playtesters finished the game in six
#    hours, and we promised forty, so now we're adding doors that
#    open very, very slowly."
#    (WINNER — it sounds like a real studio problem (promised
#    runtime vs. actual runtime), the fix is shameless padding every
#    gamer has suffered through, and the double "very" lands it.)
# 2. "We're delaying again because the game is finished, but our
#    launch trailer still promises a feature we cut in 2023 and
#    marketing refuses to lose."
#    (Credible industry satire, but it needs the reader to care about
#    trailer politics; #1 needs only to have opened a slow door.)
# 3. "We're delaying because the final boss learned to speedrun
#    himself, and honestly, at this point, he has earned the extra
#    time."
#    (Charming, but it is a fantasy joke, not an excuse a studio
#    would plausibly give — credibility is half the brief.)
# 4. "We're delaying to add the one thing players asked for in 2019,
#    which broke the three things they asked for in 2022."
#    (The date arithmetic is neat, but the joke is abstract; there
#    is no picture in the reader's head when it lands.)
# 5. "We're delaying because our 'one last polish pass' found a save
#    file that deletes the moon, and legal says that's a feature,
#    not a bug."
#    (Good bug-report energy, but "feature, not a bug" is the most
#    quoted line in software and drags the freshness down.)
ENTRY = "We're delaying because playtesters finished the game in six hours, and we promised forty, so now we're adding doors that open very, very slowly."

MAX_CHARS = 200
assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
assert "\n" not in ENTRY
assert ENTRY == ENTRY.strip(), "entry must have no surrounding whitespace"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY
    print(f"wrote {len(written)} characters to {path}")


if __name__ == "__main__":
    main()
