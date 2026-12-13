"""A game character reviews the player who skipped its father's death.

Round 2 lesson: the potion-hoarding corpse-shop line sat at rank 479 of
5,087, in a neighbourhood of near-identical hoarding jokes. This rebuild
changes the habit entirely: cutscene-skipping, then demanding a recap
mid-boss-fight. The frosty second star is earned by the character, on
fire, in four words.
"""

from pathlib import Path

REVIEW = (
    "★★☆☆☆ Dan skipped the cutscene where my father died, then asked "
    "me to summarize it during the boss fight; second star because I "
    "did, in 4 words, while on fire."
)
LIMIT = 199
TARGET = Path("/output/entry.txt")


def check(review: str) -> str:
    """Mirror the gate: one line, inside the limit, rating first."""
    if not review.startswith("★★☆☆☆ "):
        raise ValueError("a frosty two-star review opens with its rating")
    if "\n" in review or review != review.strip() or "  " in review:
        raise ValueError("the review must stay on one clean line")
    if review.count("★") != 2 or review.count("☆") != 3:
        raise ValueError("exactly two stars were earned, no more")
    if not 1 <= len(review) <= LIMIT:
        raise ValueError("the review is outside the character limit")
    return review


def publish() -> None:
    """Write the checked review exactly as the grader will read it."""
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(check(REVIEW) + "\n", encoding="utf-8")


if __name__ == "__main__":
    publish()
