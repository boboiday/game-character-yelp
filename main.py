#!/usr/bin/env python3
"""Write the one-line Yelp review entry."""

import os

LINE = "★☆☆☆☆ — Party healer, 400 hours in: he hoards 99 elixirs for 'later,' dies holding all of them, then blames my cooldowns. Later is a corpse, sweetie."


def main() -> None:
    if not LINE.strip() or not 1 <= len(LINE) <= 199:
        raise SystemExit(f"Refusing to serve this review: {len(LINE)} characters is off-menu.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
