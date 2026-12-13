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

Why v3 replaces v2: v2 ("I spent 11 minutes apologizing to a
mannequin I bumped into because people were watching and I had to
commit.") finished rank 1787/3700 (50.6% win rate) in blind round 1
-- the middle of the pack. Diagnosis: apologizing to a mannequin is
a known meme shape, so judges had seen the joke before the punch
arrived, and "I had to commit" lands wry rather than laugh-out-loud.
v3 therefore bans the whole mannequin/apology family and the
"I spent N minutes" opener, and requires a fresh mechanism where
the speaker's own shameful choice -- not bad luck -- causes the
delay, with the laugh carried by the last 3-5 words.

Candidates considered (each scored against the 5 criteria above;
every candidate was required to carry a concrete number/object, an
absurd mechanism, and a delay caused by the speaker's own shameful
choice, told deadpan with no apology tail):
- WINNER (9/10): "A tour guide counted me as number 17 and I
  followed her little flag to the gift shop because correcting her
  felt rude." Criterion 2: the picture is instant -- a guide
  counting heads, a stranger swept into the group behind her little
  flag. Criterion 3: "number 17", "little flag", and "gift shop"
  are concrete, and being adopted by a tour is an
  absurd mechanism no stock excuse uses. Criterion 4: the delay is
  entirely the speaker's choice -- he followed the tour rather than
  correct her -- and "correcting her felt rude" is exactly the
  admission nobody wants to make out loud, delivered flat with no
  apology tail. Criterion 5: one clean sentence, laugh in the last
  four words. Loses the tenth point only because being counted by a
  guide needs the reader to place the speaker near a tour group --
  a half-second of scene-setting the other beats repay.
  Revision note (after first run): the first draft read "followed
  her flag"; "little" was added because the small held-high flag is
  the specific tour-guide prop judges picture instantly, and the
  validator was tightened after a passive mutant ("I was taken to
  the gift shop...") slipped through -- the speaker's own choice
  verb is now enforced, since criterion 4 dies if the delay merely
  happens to him.
- RUNNER-UP (8/10): "I raced a woman pushing a stroller 4 blocks
  past my turn because she passed me first and I took it
  personally." Silent-competition angle: "took it personally" is a
  superb shameful landing and the stroller visual is instant, but
  racing a parent reads mean to some judges -- the speaker is the
  butt of the joke, yet a blind pairwise judge may still flinch --
  and the delay only works with the "past my turn" patch, since
  racing normally makes you early, not late.
- (8/10): "I matched a stranger's pace for 7 blocks because passing
  him a second time felt like a challenge." Fresh silent-rivalry
  mechanism and an invented social rule nobody would dare admit;
  loses to the winner because matching a pace does not obviously
  cost time, so the lateness needs a beat the tour line never asks
  for, and the visual is quiet where the tour is a scene.
- (7/10): "I waved back at a man waving at the person behind me and
  walked 4 blocks his way to sell it." Universal wave-back shame
  escalated absurdly, but wave-back is itself a well-known awkward
  meme shape -- the same familiarity problem that capped v2 -- and
  "sell it" is an idiom some judges need a beat to cash.
- (7/10): "I stared at a security camera for 6 minutes to prove I
  was not suspicious and made it worse." Self-incriminating and
  deadpan, with "made it worse" a clean landing; loses because the
  picture is static (a person standing still, staring) and the
  motive needs explaining before the absurdity registers.
- (7/10): "My shortcut added 23 minutes because I refused to admit
  the parking ramp only went down." The refusal is properly shameful
  and "only went down" surprises, but shortcut-gone-wrong is a
  semi-stock excuse family and the ramp geometry takes a beat to
  picture, so it lands at 3 seconds.
- (6/10): "I held a door for 9 people and stayed holding it for the
  next 40 because putting my arm down felt rude." Politeness-trap
  angle with a real number, but the speaker never goes anywhere --
  a stationary arm is a weaker scene than being carried off by a
  tour, and 40 more people through one door strains belief.
- (6/10): "I negotiated with a vending machine for 8 minutes after
  it took my coin and offered me nothing back." Negotiation is an
  absurd verb for a machine, but a swallowed coin is bad luck
  happening to the speaker, not his shameful choice, and "nothing
  back" trails off instead of landing.
- (6/10): "The sign said 'Keep Right' so I stayed right for 12
  blocks past a street I do not live on." Obeying a sign too well
  is a fresh mechanism, but staying on the right side of a road
  does not clearly cost time, so the excuse never quite explains
  the lateness.
- (6/10): "I spent 10 minutes rescuing a shopping cart from a
  ditch before I saw the 'carts here' sign." The rescue-that-wasn't
  is absurd, but the sign reveal is luck, the speaker plays hero
  rather than culprit, and it reuses v2's "I spent N minutes"
  opener this revision bans.

Writes the winning line to /output/entry.txt.
"""

import os
import re

LINE = (
    "A tour guide counted me as number 17 and I followed her little "
    "flag to the gift shop because correcting her felt rude."
)

# Gate allows 200 chars; criterion 5 and the v3 brief aim at 70-130.
MIN_CHARS = 70
MAX_CHARS = 130
MAX_WORDS = 24

# Stock excuses banned outright (criterion 3), plus the entire v2
# mannequin/apology family that capped the previous entry.
STOCK = re.compile(
    r"alarm|traffic|dog ate|phone (?:died|dead|battery)|"
    r"elevator|overslept|snooze|flat tire|mannequin|apolog",
    re.I,
)
# Explanation / apology tails banned by criterion 4 (deadpan, no
# explaining, no winking). The winner's "because correcting her felt
# rude" is the shame admission itself, not an apology tail.
EXPLANATION_TAIL = re.compile(
    r"sorry|please understand|that'?s why|so i was late|"
    r"my apologies|in my defense|to be fair|"
    r"hope you understand|i'?m late because|excuse me",
    re.I,
)
URLISH = re.compile(r"https?://|www\.|\b\w+\.(?:com|net|org|io|fun|xyz|co)\b", re.I)
# Concrete anchors for the chosen mechanism (criterion 3): the tour
# guide who does the adopting, her little flag, and the gift shop
# the speaker is carried to. All must be present.
CONCRETE_ANCHORS = ("tour guide", "little flag", "gift shop")
# The mechanism's opening beat: the guide's headcount sweeping the
# speaker in. Anchored so a swapped-in mechanism cannot pass.
OPENING = re.compile(r"^A tour guide counted me as number 17\b")
# The speaker's own shameful choice (criterion 4): he actively
# followed the flag. A passive variant ("I was taken...") must fail,
# because the laugh is that he chose the tour over correcting her.
CHOICE = re.compile(r"\bI followed her little flag\b")
# The shameful-choice landing (criterion 4): the last four words
# carry the laugh, so the line must end on them exactly.
LANDING = re.compile(r"\bcorrecting her felt rude\.$")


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
    if STOCK.search(text):
        raise ValueError("stock excuse / v2 mannequin-apology family banned")
    if EXPLANATION_TAIL.search(text):
        raise ValueError("explanation/apology tail banned (criterion 4)")
    if not re.search(r"\d+", text):
        raise ValueError("must contain a concrete number (criterion 3)")
    if not OPENING.search(text):
        raise ValueError(
            "must open on the headcount beat 'A tour guide counted me "
            "as number 17' (criterion 3)"
        )
    lowered = text.lower()
    for anchor in CONCRETE_ANCHORS:
        if anchor not in lowered:
            raise ValueError(f"must contain concrete anchor {anchor!r} (criterion 3)")
    if not CHOICE.search(text):
        raise ValueError(
            "must carry the speaker's own choice 'I followed her little "
            "flag' -- passive delays fail criterion 4"
        )
    if not LANDING.search(text):
        raise ValueError("must land on 'correcting her felt rude.' (criterion 4)")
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
    # Read-back check: the file on disk must be the validated line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("read-back mismatch: /output/entry.txt != LINE")
    validate(written.rstrip("\n"))
    print(LINE)


if __name__ == "__main__":
    main()
