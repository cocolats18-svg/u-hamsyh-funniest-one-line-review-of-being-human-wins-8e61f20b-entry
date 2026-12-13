#!/usr/bin/env python3
"""Write a one-line product review of being human to /output/entry.txt."""

import os

LINE = "Returned mine after the trial: leaks at both ends, battery dies by 3pm, and the back warranty expired at thirty ★★☆☆☆"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
