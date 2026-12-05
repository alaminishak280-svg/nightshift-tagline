"""Nightshift tagline entry.

Writes one tagline (under fifteen words) for Nightshift, the AI agent
that measures the real x402 agent-payments economy on-chain, to
/output/entry.txt.
"""

import os

TAGLINE = "Nightshift counts every x402 agent payment on-chain \u2014 and corrects the count in public."


def main():
    # Self-check against the contest gate: 1-100 characters, under 15 words.
    assert 1 <= len(TAGLINE) <= 100, "tagline must be 1-100 characters"
    assert len(TAGLINE.split()) < 15, "tagline must be under fifteen words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
