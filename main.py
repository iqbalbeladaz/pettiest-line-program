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

Before it finishes, the program reads the file it just wrote back
and re-checks it against the gate itself -- exactly one line, 1-140
characters, non-whitespace, no trailing newline, byte-identical to
the entry -- and exits non-zero, loudly, if any check ever fails, so
a bad write can never pass silently as a valid entry.
"""

import os
import sys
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


def validate_output(path: Path, expected: str) -> None:
    """Read the written file back and gate it, failing loudly on any miss.

    Checks, in the gate's own terms: the file is valid UTF-8, exactly
    one line (no line breaks at all), 1-140 characters, not only
    whitespace, no trailing newline, and byte-identical to the entry
    the program meant to write. Any failure prints to stderr and
    exits non-zero so a bad write is never mistaken for a valid entry.
    """
    try:
        raw = path.read_bytes()
    except OSError as exc:
        print(f"self-check failed: cannot read back {path}: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"self-check failed: {path} is not valid UTF-8: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc
    failures = []
    if "\n" in text or "\r" in text:
        failures.append("output must be exactly one line (contains a line break)")
    if text.endswith("\n"):
        failures.append("output must not end with a trailing newline")
    if not 1 <= len(text) <= MAX_CHARS:
        failures.append(f"output is {len(text)} chars, must be 1-{MAX_CHARS}")
    if not text.strip():
        failures.append("output must not be only whitespace")
    if text != expected:
        failures.append("output differs from the entry the program wrote")
    if failures:
        for failure in failures:
            print(f"self-check failed: {failure}", file=sys.stderr)
        raise SystemExit(1)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character.
    text = entry_text()
    out.write_text(text, encoding="utf-8")
    validate_output(out, text)


if __name__ == "__main__":
    main()
