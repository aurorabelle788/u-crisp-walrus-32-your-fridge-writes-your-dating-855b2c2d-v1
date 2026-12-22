"""Your Fridge Writes Your Dating Profile.

The fridge, writing in earnest on its owner's behalf, offers one piece of
evidence from the freezer drawer and lets the punchline do the courting.
"""

import os

ENTRY = (
    "A hopeless romantic has kept a slice of their ex's wedding cake in my "
    "freezer since 2023 — swipe right before they start saving a slice of yours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
