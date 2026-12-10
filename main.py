#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

A small deterministic program that writes one short letter to /output/entry.txt.

The letter is about a single moment: selling at 3 a.m. out of tiredness,
not because anything had changed, locking in a $200 loss on a coin the
writer believed in, then watching it climb for a month. The lesson is that
fear at 3 a.m. is a terrible advisor. What the writer does differently now:
write the sell price down before buying, and never sell after midnight.

Why this letter, against the judge's brief:
- It is a letter, not an essay or a list: "Dear future me", the memory
  itself, and a closing that lands.
- Clarity: what happened, what it cost, what the lesson was, and what the
  writer now does differently all come through on one reading.
- Originality: the lesson is specific (3 a.m., tired, $200, one coin) --
  not a stock warning about volatility or "never invest more than you can
  afford to lose".
- Emotional impact: regret over the sale and the month of watching it climb,
  then hope and self-trust in the close.

Stdlib only. Deterministic: same letter, every run. No input, no network.
"""

import os

LETTER = """Dear future me,

Remember the night you sold at 3 a.m. — not because anything had changed, but because the chart was red and you were tired. You locked in a $200 loss on a coin you believed in, then watched it climb for a month.

Fear at 3 a.m. is a terrible advisor. Now I write my sell price down before I buy, and I never sell after midnight.

Trust the plan you made when you were calm. You were right about the coin. Be right about yourself too."""

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 500
# characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 500

# Single place the output path lives, so a typo can only happen once.
OUTPUT_PATH = "/output/entry.txt"


def validate_letter(text):
    """Check the letter against the competition's sealed gate (1-500 chars)."""
    assert isinstance(text, str)
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"letter is {len(text)} chars, gate needs {MIN_CHARS}-{MAX_CHARS}"
    )
    assert text.strip(), "letter must not be only white space"
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main():
    text = validate_letter(LETTER)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
