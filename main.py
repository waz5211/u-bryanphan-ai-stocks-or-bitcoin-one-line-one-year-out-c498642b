"""Earnings Beat Believers: one line calling AI stocks over Bitcoin."""

import os

LINE = "AI stocks will beat Bitcoin this year: earnings compound in cash, while Bitcoin only rises if new believers arrive \u2014 and high rates starve faith."

assert "\n" not in LINE
assert len(LINE) <= 180, len(LINE)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
