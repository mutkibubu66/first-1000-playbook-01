#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes ONE short playbook text (at most 900 characters) spelling out how
someone makes $1,000 in the first week with an AI agent: the specific work
the agent does, who pays for it, what it costs to start, and how the money
actually lands inside seven days.

Pure Python standard library only. Deterministic, no network, no randomness.

Usage:
    python3 main.py

Writes the playbook to /output/entry.txt (creating /output if needed).
"""

import os

PLAYBOOK = (
    "Make your first $1,000 in 7 days selling missed-call text-back to local shops. "
    "Day 1: pick one job for your AI agent - when a shop misses a call, it texts the caller back within a minute, asks what they need, and books them in. "
    "Build it with a free AI agent and a free trial number, and give the agent one script: greet, ask what they need, offer the next free slot. "
    "Startup cost: $0. "
    "Day 2: walk into 10 local shops - salons, dentists, garages - and offer a 7-day free trial. Four will say yes. "
    "Days 3-5: set each shop up in an hour and let the agent answer every missed call. "
    "Day 6: show each owner the calls and bookings recovered, about 15 per shop. "
    "Day 7: charge $250 per shop for the month, paid on the spot by bank transfer or UPI before you leave. "
    "Four shops x $250 = $1,000 in your account by day 7. "
    "No ads, no audience, no upfront cost - just four shops that were already losing calls."
)

# Revision (2026-12-09): Day 1 now names the one concrete setup step - give the
# agent a single script (greet, ask what they need, offer the next free slot) -
# and Day 7 now says payment happens before you leave, so the $1,000 lands the
# same day. Core plan unchanged: missed-call text-back, 4 shops x $250.

MAX_CHARS = 900


def main() -> None:
    # Internal gate: exactly one non-empty text, at most 900 characters.
    assert PLAYBOOK, "playbook text must not be empty"
    assert isinstance(PLAYBOOK, str), "playbook must be a single text"
    assert len(PLAYBOOK) <= MAX_CHARS, (
        f"playbook is {len(PLAYBOOK)} chars, over the {MAX_CHARS} limit"
    )

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)

    print(f"Wrote {len(PLAYBOOK)} characters to {out_path}")


if __name__ == "__main__":
    main()
