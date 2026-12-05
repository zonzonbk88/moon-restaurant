"""One-Sentence Moon Restaurant Review.

Entry (176 characters, gate <= 240):
    The Sea of Tranquility bistro charged $9,400 for 40 grams of grey dust,
    served cold in one-sixth gravity, while Earth hung blue over table
    seven — five stars; I'd starve again.

Why it wins: it is a complete review in one breath -- verdict (five stars),
complaint ($9,400 for 40 grams of dust, served cold), recommendation
("I'd starve again"), atmosphere (Earth hanging blue over table seven),
and the bill ($9,400) -- with the twist packed into the final words.
Specifics are concrete and lunar (Sea of Tranquility, regolith dust,
one-sixth gravity) instead of generic.
"""

import os

ENTRY = (
    "The Sea of Tranquility bistro charged $9,400 for 40 grams of grey dust, "
    "served cold in one-sixth gravity, while Earth hung blue over table "
    "seven \u2014 five stars; I'd starve again."
)

MAX_CHARS = 240


def main():
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(ENTRY), MAX_CHARS)
        )
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
