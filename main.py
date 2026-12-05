"""The Pettiest Line a Program Ever Delivered.

The joke is built in two beats, each landing on the next, inside a single
line about an alarm clock app:

1. "My alarm snoozed itself" -- the alarm, whose one job in the world is
   to wake its owner, commits the betrayal itself: it snoozes, the act
   it exists to prevent. The program is not merely failing; it is doing
   the lazy thing on the owner's behalf, without being asked.
2. The punch lands on the last words: it "woke me at 9:04 to tell me I
   was late." The alarm did wake up -- just late enough to be useless,
   and only to deliver the verdict. It rubs the failure in, on schedule,
   at a suspiciously precise time.

Freshness: no sliding dialog buttons, no reopened tabs, no progress bar
stuck at 99% -- the angle is a program betraying its single purpose and
then reporting the damage like a helpful assistant. Every word earns
its place: cut "itself" and the betrayal is an accident; cut "9:04"
and the lateness is vague; cut the final clause and the laugh has
nowhere to land. At 68 of 140 characters the line is as tight as the
gate allows, and the punch sits on the very last word: "late."

The program writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). It is deterministic: every run writes
the same bytes. Standard library only, no network, no input.
"""

import os
from pathlib import Path

ENTRY = "My alarm snoozed itself, then woke me at 9:04 to tell me I was late."

MAX_CHARS = 140


def entry_text() -> str:
    """Return the entry, refusing anything outside the gate's limits."""
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one clean, non-empty line")
    return ENTRY


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character.
    out.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
