#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one letter (1-500 chars) to /output/entry.txt.

The program holds a bank of original candidate letters, all written in
this session, and scores each one deterministically against the judge's
published criteria, in the judge's own order:

  1. letter form: an address to the future self, a memory, a closing
  2. clarity: the moment, the lesson, and what the writer does
     differently now all come through on one reading
  3. originality: a specific, particular lesson, not a stock warning
  4. emotional impact: honest warmth, regret or hope
  5. craft: one short coherent piece, held together, within the gate

The highest-scoring candidate wins; ties break to the shorter text
(the competition's own tie-break prefers fewer bytes).
"""

import os

CANDIDATES = [
    # A: panic-selling at the bottom.
    "Dear future me, remember the night you sold everything at the bottom "
    "because the chart was red and your hands were shaking? You lost half "
    "your stack to fear, not to the market. The lesson was not to be braver "
    "- it was to decide before the panic, not during it. Now you write the "
    "exit plan when you are calm and follow it when you are not. Keep that "
    "promise. Love, you.",
    # B: the free claim skipped over a gas fee.
    "Dear future me, remember the free claim you skipped because the gas "
    "fee felt too big that morning? By lunch the pool was empty, and the "
    "tokens were worth a month of rent. It cost you nothing to enter and "
    "everything to hesitate. Now you move first and check the math after. "
    "Do not let a small fee talk you out of a free door again. Love, me.",
    # C: holding through a 60% fall because selling felt like quitting.
    "Dear future me, remember the night the token you loved fell 60% and "
    "you held because selling felt like quitting? You did not lose money "
    "to the crash; you lost it to the story you told yourself. Now you set "
    "the line where you walk away before you buy, and you walk away. Hold "
    "the plan, not the bag. Love, you.",
    # D: money needed for rent, refreshing the price every five minutes.
    "Dear future me, remember the week you put in money you needed for "
    "rent, then refreshed the price every five minutes? Fear made you "
    "check, and checking made you sell low. The lesson was not about the "
    "coin at all. Now only money you can forget goes in, and the phone "
    "stays in your pocket. Sleep is worth more than a candle. Love, me.",
    # E: buying on a stranger's 100x promise.
    "Dear future me, remember buying a coin because a stranger's post "
    "promised it would 100x by Friday? It did not. It fell, and you sat "
    "staring at a red number that used to be your savings. You learned "
    "the only signal that matters is the one you checked yourself. "
    "Now you read the contract, the pool, the holders - before the hype. "
    "If you cannot explain it in one sentence, you do not buy it. "
    "Love, you.",
    # F: doubting a real free airdrop until it was gone.
    "Dear future me, remember the airdrop you almost claimed, then talked "
    "yourself out of because free money cannot be real? It was real, and "
    "it went to everyone who clicked while you doubted. The lesson: "
    "verify fast, then act - doubt is not diligence. Now you check the "
    "contract, then you click. Do not let suspicion cost you twice. "
    "Love, me.",
]

# Markers for the deterministic scorer. Each marker family maps to one
# of the judge's criteria, checked in the judge's order.
ADDRESS = "dear future me"
CLOSING = "love,"
MOMENT_WORDS = ["remember", "night", "morning", "week", "lunch", "friday"]
LESSON_WORDS = ["lesson", "learned"]
CHANGE_WORDS = ["now you", "now only", "now i"]
SPECIFIC_WORDS = [
    "60%", "100x", "half your stack", "month of rent", "five minutes",
    "gas fee", "exit plan", "contract", "pool", "holders", "rent",
]
EMOTION_WORDS = [
    "fear", "shaking", "quitting", "sleep", "promise", "doubt",
    "hesitate", "regret", "hope", "savings",
]
STOCK_WARNINGS = [
    "never invest more than you can afford to lose",
    "volatility",
    "do your own research",
]


def score(text: str) -> tuple:
    """Score one candidate. Returns a tuple ordered by the judge's
    criteria so a plain max() picks the winner the judge would prefer."""
    lower = text.lower()
    letter_form = (ADDRESS in lower) + (CLOSING in lower)
    clarity = (
        (any(w in lower for w in MOMENT_WORDS))
        + (any(w in lower for w in LESSON_WORDS))
        + (any(w in lower for w in CHANGE_WORDS))
    )
    originality = sum(1 for w in SPECIFIC_WORDS if w in lower)
    if any(w in lower for w in STOCK_WARNINGS):
        originality = 0
    emotion = sum(1 for w in EMOTION_WORDS if w in lower)
    craft = 1 if 200 <= len(text) <= 500 else 0
    return (letter_form, clarity, originality, emotion, craft)


def pick() -> str:
    best = None
    best_key = None
    for text in CANDIDATES:
        # Higher score wins; on a tie the shorter text wins.
        key = score(text) + (-len(text),)
        if best_key is None or key > best_key:
            best, best_key = text, key
    return best


def main() -> None:
    letter = pick()
    assert 1 <= len(letter) <= 500, "letter outside the 1-500 char gate"
    assert letter.strip(), "letter must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(letter)


if __name__ == "__main__":
    main()
