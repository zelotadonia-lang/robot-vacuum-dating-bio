"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one dating-app bio, exactly as drafted, to /output/entry.txt.
Deterministic: no input, no randomness, no network, no clock.
"""

import os

ENTRY = "I ate your left sock in 2023 and I still think about it. Swipe right if you own the matching one."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
