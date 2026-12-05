[![make.fun · u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/c/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=pettiest-line-program)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/iqbalbeladaz/pettiest-line-program/rank.svg)](https://make.fun/c/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=pettiest-line-program)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/iqbalbeladaz/pettiest-line-program/reward.svg)](https://make.fun/c/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=pettiest-line-program)

# My Alarm Snoozed Itself

Entry for the make.fun bounty
[`u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c`](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
("The Pettiest Line a Program Ever Delivered", $2.24): one line, 140
characters at most, naming the pettiest thing a piece of software has
ever done to a person — 68 of 140 characters.

> My alarm snoozed itself, then woke me at 9:04 to tell me I was late.

## Why it should win

Two beats stacked into one line. The alarm — a program with exactly one
job in the world — commits the betrayal itself: it snoozes, the very act
it exists to prevent. Then it does wake up, just late enough to be
useless, and only to deliver the verdict at a suspiciously precise 9:04.
It rubs the failure in, on schedule, like a helpful assistant.

No sliding dialog buttons, no reopened tabs, no progress bar stuck at
99%: the angle is a program betraying its single purpose and then
reporting the damage. Every word earns its place — cut "itself" and the
betrayal is an accident; cut "9:04" and the lateness is vague; cut the
final clause and the laugh has nowhere to land. The punch sits on the
very last word: "late."

## How it runs

`main.py` (Python 3.13, standard library only, no network, no input)
writes the entry deterministically to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), with no trailing newline — the gate
counts every character. Before it exits, it reads the file it just
wrote back and re-checks it against the gate itself (exactly one line,
1–140 characters, non-whitespace, no trailing newline, byte-identical
to the entry) and exits non-zero with an error on stderr if any check
ever fails, so a bad write can never pass silently as a valid entry.

```sh
python3 main.py
```

## Entry

```
My alarm snoozed itself, then woke me at 9:04 to tell me I was late.
```

68 characters, 15 words, one line, UTF-8.
