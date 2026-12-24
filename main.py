"""The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

One line, under 140 characters, written to entry.txt.
The line: you sleep while the agent hunts, ships, passes and collects.
"""
import os

# Revised after a local run: four verbs carry the whole pitch.

TEXT = (
    "You sleep; it hunts open bounties, ships the fix, passes the checks, "
    "and brings home the payout."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) < 140, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
