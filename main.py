#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest One-Line Excuse Your Elevator
Gave for Stopping Between Floors".

Five candidates were drafted against the brief (first-person elevator voice,
one concrete petty grudge, punchline in the back half, <=160 chars):
  1. Stopped between 6 and 7; guy from 7 pressed the button eleven times;
     now he gets the one floor with no doors. (135 chars)
  2. Karen on 9 jams the Close Door button; this is the only spot where she
     can't press anything. (136 chars)
  3. Toddler from 4 licked the buttons again; needed somewhere his mother
     couldn't reach the alarm. (126 chars)
  4. Man in 4 talks to the elevator like a taxi; parked between 3 and 4,
     the only floor nobody can enter or leave. (129 chars)
  5. Guy from 12 pressed all fourteen buttons again, so the elevator picked
     the only floor he didn't. (128 chars)

Candidate 5 wins: the grudge is the most specific (a named floor, an exact
button count, a repeat offence), the voice is unmistakably the machine
itself, and the punchline lands in the final clause as a piece of petty
elevator logic rather than a generic "needed a break" gag.
"""

import os

ENTRY = (
    "I stopped between floors because the guy from 12 pressed all fourteen "
    "of my buttons again, so I picked the only floor he didn't."
)


def validate(entry: str) -> None:
    """Fail hard if the entry would break the bounty gate or the brief."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry.strip() != entry or not entry.strip():
        raise ValueError("entry must not be blank or padded with whitespace")
    if entry.startswith(('"', "'")) and entry.endswith(('"', "'")):
        raise ValueError("no quotation marks around the whole line")
    lowered = entry.lower()
    if not lowered.startswith("i "):
        raise ValueError("entry must open in the elevator's first-person voice")
    if "stopped between floors" not in lowered:
        raise ValueError("entry must name the offence: stopping between floors")
    if "button" not in lowered:
        raise ValueError("entry must keep its concrete petty detail (the buttons)")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
