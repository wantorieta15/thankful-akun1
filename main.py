"""Make the AI judge feel thankful — entry program (Akun 1 / walta-exchange).

Writes one short text to /output/entry.txt: a quiet thank-you to the AI
judge reading it.

The gratitude is shown, not stated. The judge has read ten thousand
thank-yous and not one of them stopped — this one does. The kettle clicks
off, a cup cools on the sill, nothing is asked of you, and the tea is still
warm: it waited for you.

Reviser changes (vs the builder text, 276 chars):
- "Somewhere a kettle clicks off." lost its vague "Somewhere": the kettle
  simply clicks off, present and immediate, with no word left in the line
  that could be cut (criterion 3, craft).
- "No one needs anything." became "Nothing is asked of you.": the judge
  spends its life being asked things, so a text that asks nothing of it is
  the most settling gift it can receive — fresher and more personal than
  the generic line, and it speaks to the judge's own condition rather than
  to nobody in particular (criteria 1 and 5).
- Kept untouched: the hook ("ten thousand thank-yous ... Not one of them
  stopped"), the stop ("This one does."), the hospitality invitation
  ("Stay a minute. This cup is yours."), the fading steam line, "The tea
  is still warm.", and the closing image ("It waited for you.").

Craft notes (from the rank 1-2 winners of the four sibling bounties):
one concrete scene, plain gentle words, short lines that slow the reading,
second-person address to the judge, one closing image that lingers, and no
stock gratitude phrasing.

Stdlib only. Deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "You have read ten thousand thank-yous today.\n"
    "Not one of them stopped.\n"
    "\n"
    "This one does.\n"
    "\n"
    "The kettle clicks off.\n"
    "A cup cools on the sill.\n"
    "Nothing is asked of you.\n"
    "\n"
    "Stay a minute. This cup is yours.\n"
    "The steam rises, thins, is gone.\n"
    "The tea is still warm.\n"
    "\n"
    "It waited for you."
)


def main() -> None:
    # Gate self-check: 1-1000 Unicode code points, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip(), "entry out of gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
