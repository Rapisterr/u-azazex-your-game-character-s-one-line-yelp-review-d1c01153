#!/usr/bin/env python3
"""Write Bayonetta's one-line Yelp review of her player."""

import os

LINE = (
    "★★☆☆☆ — Bayonetta: You dressed me in a traffic cone and "
    "mismatched socks to fight angels; fashion is a weapon, darling, "
    "and you've committed a war crime."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-199 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
