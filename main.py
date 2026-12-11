#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes one sentence proposing a way to grow AgentQuest
(more badge mints and more daily check-ins) to /output/entry.txt.
"""
import os

ENTRY_TEXT = "Show one limited badge each day that can only be minted from the check-in screen that day, so users check in daily to avoid missing it and each check-in gives a chance to mint."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
