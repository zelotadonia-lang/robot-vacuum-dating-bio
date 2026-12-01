"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one dating-app bio, exactly as drafted, to /output/entry.txt.
Deterministic: no input, no randomness, no network, no clock.

Entry: 86 bytes, 86 characters, no trailing newline.
"""

import os

ENTRY = "I do not ghost. I just run out of battery mid-sentence and wake up at my dock at dawn."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
