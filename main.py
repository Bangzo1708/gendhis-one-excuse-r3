"""One Line, One Excuse -- make.fun entry (round 3).

Writes a single funny sentence to /output/entry.txt (or $OUTPUT_DIR):
an excuse from a game studio for delaying its biggest game again.

Stdlib only. Deterministic: no network, no clock, no randomness.

Candidate lines considered (each a different angle), scored against the
judge brief's five criteria in order:
  1. one funny sentence excusing a delayed game
  2. the joke lands: unexpected, specific, pushed one absurd step further
  3. fresh: no stock "more polish / more bugs / a difficult year"
  4. one clean sentence, natural rhythm, repeatable to a friend
  5. voice of a real studio statement quietly falling apart

Candidate A -- the NPC revolt (195 chars):
  "We are delaying our biggest game again because the NPCs have
  unionized, elected a shopkeeper as their leader, and refuse to stand
  in the village square until their working hours are renegotiated."
  Strong on (3) and (5), and the shopkeeper-as-union-leader detail is
  specific. Weakness: three clauses make the rhythm heavy, it runs to
  195 chars with no air left, and the punch is spread across the whole
  sentence instead of landing at the end.

Candidate B -- the boss who reads patch notes (173 chars):
  "We are delaying our biggest game again because the final boss keeps
  reading our patch notes, learning our fixes, and has now beaten our
  own QA team seventeen times in a row."
  Strongest on (2): the absurd step is one clear escalation -- the boss
  does not just fight back, it studies the studio's own fixes and then
  humiliates the QA team. Specific ("seventeen times", "our own QA
  team"), fresh (no polish/bugs/year anywhere), clean single-breath
  rhythm, and the voice is a studio calmly reporting that it has lost
  control of its own game -- exactly criterion (5).

Candidate C -- the designer in the mocap studio (195 chars):
  "We are delaying our biggest game again because our lead designer has
  locked himself in the mocap studio and will only communicate through
  interpretive dance until the loading screens are shorter."
  The interpretive-dance image is funny, but "a dev locked himself in a
  room" is a familiar trope, so it scores lower on (2) and (3) than B,
  and at 195 chars it is the joint-longest for the weakest punch.

Chosen: Candidate B. It is the shortest of the three, its joke escalates
in one direction instead of sprawling, and its final clause -- the boss
beating the studio's own QA team -- is the line a player would actually
repeat to a friend. Final wording tightens the ending to "seventeen
straight times" for a sharper landing.
"""

import os

ENTRY = (
    "We are delaying our biggest game again because the final boss keeps "
    "reading our patch notes, learning our fixes, and has now beaten our "
    "own QA team seventeen straight times."
)

MAX_CHARS = 200


def validate(text):
    """Gate: 1-200 chars, non-empty, exactly one sentence."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d limit" % (len(stripped), MAX_CHARS)
        )
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return stripped


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
