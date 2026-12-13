"""Your Wallet's One-Line Yelp Review of Your Spending.

A worn-out wallet reviews its owner's spending, Yelp-style.
Writes the one-line review to /output/entry.txt and prints it.
Deterministic: the same line every run.
"""

import os

ENTRY = (
    "One star. You spent $67 on candles, $0 on groceries, then asked me "
    "\u2014 holding $1.12 \u2014 why dinner was 'a vibe' tonight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
