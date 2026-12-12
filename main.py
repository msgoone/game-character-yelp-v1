"""Game character's one-line Yelp review of the player who controls them.

Star rating up front, one concrete hoarding habit, payoff last.
"""

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 214 healing potions in my bag, "
    "'for the final boss.' I died to a tutorial rat "
    "holding a full pharmacy. Would not be controlled again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
