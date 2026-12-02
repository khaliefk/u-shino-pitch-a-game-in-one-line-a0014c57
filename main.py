"""Pitch a Game in One Line: write the one-line pitch to /output/entry.txt."""

import os

PITCH = (
    "Second Hands: possess only a sleeping guard's left hand, crawl it "
    "across his desk, grab his keys, unlock the vault before he wakes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
