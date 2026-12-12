#!/usr/bin/env python3
"""Write the noodle's one-line Yelp review to /output/entry.txt."""

import os

LINE = (
    "★☆☆☆☆ 'Last one,' he said Monday. Third packet this week, "
    "boiled 2:07 a.m. in an unwashed mug, essay due at nine still blank — "
    "I'm not dinner, I'm his snooze button, seasoned."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE == LINE.strip() and "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
