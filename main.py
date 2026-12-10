"""The Funniest One-Line Excuse for Being Late (make.fun).

Candidates drafted and weighed for dryness, specificity and surprise:
1. My alarm did its job; I held a referendum and sleep won in a landslide.
2. Sorry - my toddler hid one shoe, and the other refused to go out alone.
3. A pigeon looked at me like it knew something, so I had to hear it out.
4. My GPS said 'recalculating' with such disappointment I pulled over.
5. I spent twenty minutes proving to my cat the closed door was not personal.
6. Sorry I'm late - my keys were in the fridge and the milk was in my bag.

Winner: candidate 6, sharpened. The swapped keys/milk is one concrete,
human image of a tired brain; ending on everyone needing to regroup
treats the objects as fellow casualties, which is drier than a big punchline.
"""

import os

LINE = (
    "Sorry I'm late - my keys were in the fridge, "
    "the milk was in my bag, and we all needed a minute to regroup."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
