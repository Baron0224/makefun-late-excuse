#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Gate: /output/entry.txt, 1-200 chars, single line.

Judge criteria, in RULES order:
1. It is a one-line excuse for being late.
2. Funny, lands in 2 seconds, punchline is clear.
3. Concrete details + absurd reason (not a generic excuse).
4. Unexpected + deadpan -- nobody would dare say it out loud,
   no explaining, no winking.
5. Short and clean.

Retrospective constraint: prior one-liners went unranked on generic
punchlines. This entry therefore requires a concrete mechanism plus
an unexpected final landing, and bans stock excuses outright
(alarm did not ring / traffic / dog ate it / phone died / elevator
broke).

Candidates considered (scored against the 5 criteria above):
- "My GPS rerouted me through a wedding, and I had to wait for the
  bouquet toss to cross the aisle." (6/10): concrete wedding detail
  and a clean aisle landing, but GPS rerouting reads as a traffic
  excuse in costume and the wait is passive, not embarrassing.
- "I got stuck in a revolving door with a man carrying 14 baguettes
  and neither of us would let go first." (8/10): strongest visual --
  14 baguettes in a revolving door is instant -- and the pride
  standoff is deadpan; loses a point because the mechanism needs a
  beat to picture the door geometry, so it lands at 3 seconds.
- "My cat sat on my only clean shirt for 37 minutes and I respected
  the territorial claim." (7/10): 37 minutes and territorial claim
  are nicely deadpan, but cat-on-clothes is a well-worn excuse
  family and "respected" softens the embarrassment.
- "A toddler in the elevator pressed all 22 buttons and then pointed
  at me when his mom asked who did it." (7/10): 22 buttons is
  concrete and the blame-point is a real surprise, but the toddler
  does the funny work, not the speaker -- criterion 4 wants the
  speaker's own shameful admission.
- "I was held hostage by a self-checkout machine that kept demanding
  I remove the item I was already holding in the air." (7/10): the
  checkout loop is a genuine absurd mechanism, but "held hostage"
  oversells it and the last clause explains the loop instead of
  landing on a punch word.
- "I followed a man in a hi-vis vest for 6 blocks because I assumed
  he knew where the emergency was." (8/10): 6 blocks and hi-vis are
  concrete, the assumption is absurd and self-incriminating; loses
  to the winner because "emergency" opens a question the line then
  has to carry, while the winner closes its own loop.
- WINNER (9/10): "11 minutes" gives the concrete clock, the
  mannequin gives the absurd object, and "I had to commit" is the
  unexpected landing -- the delay was not the bump but the speaker's
  refusal to break character in front of witnesses. It is exactly
  the admission nobody wants to make out loud, told deadpan with no
  apology tail.
- Top-level revision: the draft's vague "people were watching"
  became "three shoppers were watching" -- a counted, specific
  audience raises criterion 3 (concrete detail) and sharpens the
  shame: three strangers saw the whole 11-minute apology and the
  speaker still would not break. The validator now enforces both
  a "<number> minutes" clock and a counted-witness phrase, so the
  specificity cannot silently regress. Final line: 117 chars,
  21 words.

Writes the winning line to /output/entry.txt.
"""

import os
import re

LINE = (
    "I spent 11 minutes apologizing to a mannequin I bumped into "
    "because three shoppers were watching and I had to commit."
)

MAX_CHARS = 150  # gate allows 200; stricter for criterion 5
MAX_WORDS = 24
MIN_CHARS = 40

# Stock excuses banned by the retrospective (criterion 3).
STOCK = re.compile(
    r"alarm|traffic|dog ate|phone (?:died|dead|battery)|"
    r"elevator (?:broke|broken|stuck)|overslept|snooze|flat tire",
    re.I,
)
# Explanation / apology tails banned by criterion 4 (deadpan, no explaining).
EXPLANATION_TAIL = re.compile(
    r"sorry|please understand|that'?s why|so i was late|"
    r"my apologies|i apologize|in my defense|to be fair|"
    r"hope you understand|i'?m late because",
    re.I,
)
URLISH = re.compile(r"https?://|www\.|\b\w+\.(?:com|net|org|io|fun|xyz|co)\b", re.I)
# Concrete-object requirement (criterion 3): a specific physical noun,
# not a generic claim. The winner's object is "mannequin".
CONCRETE_OBJECTS = (
    "mannequin", "baguette", "revolving door", "self-checkout",
    "hi-vis", "bouquet", "shirt", "elevator button",
)
# Counted-witness requirement (top-level revision, criterion 3):
# the audience must be a specific counted group, never vague "people".
COUNTED_WITNESS = re.compile(
    r"\b(?:two|three|four|five|six|\d+)\s+"
    r"(?:shoppers|witnesses|strangers|cashiers|onlookers)\b",
    re.I,
)


def validate(text=None):
    """Stricter than the gate: raises ValueError on any failure."""
    text = LINE if text is None else text
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} outside {MIN_CHARS}..{MAX_CHARS}")
    if text != text.strip():
        raise ValueError("leading/trailing whitespace")
    if any(c in text for c in "\n\r\t"):
        raise ValueError("must be a single line, no newline/tab")
    if URLISH.search(text):
        raise ValueError("URLs/domains are not allowed")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("single sentence ending in exactly one period")
    if any(c in text for c in "!?"):
        raise ValueError("deadpan: no ! or ? terminators")
    if not re.search(r"\d+\s+minutes\b", text):
        raise ValueError("must carry a concrete '<number> minutes' clock")
    if not any(obj in text.lower() for obj in CONCRETE_OBJECTS):
        raise ValueError("must contain a concrete object (criterion 3)")
    if not COUNTED_WITNESS.search(text):
        raise ValueError("audience must be a counted witness group, not vague 'people'")
    if STOCK.search(text):
        raise ValueError("stock excuse banned (alarm/traffic/dog/phone/elevator)")
    if EXPLANATION_TAIL.search(text):
        raise ValueError("explanation/apology tail banned (criterion 4)")
    # Unexpected landing: the final clause must end on a short punch
    # word, not trail off into explanation. Winner ends "had to commit."
    if not re.search(r"\bhad to commit\.$", text):
        raise ValueError("must land on the unexpected final punch 'had to commit.'")
    words = [w for w in text.split() if any(c.isalnum() for c in w)]
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words exceeds {MAX_WORDS}")
    return True


def main():
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
