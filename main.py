#!/usr/bin/env python3
"""Cat's Out-of-Office (remake) — one feline auto-reply to /output/entry.txt.

Craft notes (why this line, and why it differs from the first entry):
The original entry played the "servant is on vacation, I'm management
now" card: meetings cancelled, dinner moved up, email sat on. It
ranked 3645/4578 in round 1, so this remake abandons that framing
entirely — no "servant", no "management", no vacation announcement.

The new angle is a power grab told as inbox administration. It opens
with the deadpan self-introduction an auto-reply would never contain
("Hi, this is the cat."), then escalates in three beats of office
bureaucracy, each one more cat than the last:

1. Self-dealing first: the cat approves its own raise, and the raise
   is denominated in the only currency a cat respects — "(two
   dinners)". The parenthetical is the concrete kicker; a vague
   "raise" is a joke, two dinners is a picture.
2. Power over the reader second: "denied your meeting" — not
   cancelled (passive, corporate) but denied, like a request the cat
   personally reviewed and rejected.
3. The closer lands on the physical gag: everything else was "marked
   read by sitting on it", which is both how a cat actually processes
   a keyboard and the most honest inbox-zero strategy ever filed.

Structure choices: one sentence after the greeting so it reads as a
single auto-reply breath; the three verbs (approved / denied /
marked) are parallel past-tense office actions, which makes the
absurdity feel procedural rather than random; "everything else"
quietly implies the reader's email was the least important item in
the box. At 177 characters it sits comfortably inside the 1-200
limit with room to spare, all ASCII, so no encoding surprises.

Rejected drafts, for the record:
- A password-theft angle ("left me the password, deadlines are now
  nap-based") — funny, but "nap" is the most overused cat word in
  this field and the password premise needs explaining.
- Filing the thread "under 'sat on it'" — good image, weaker than
  the raise because it gives the cat no motive.
The raise won because it gives the cat an agenda: this is not a cat
covering for its human, it is a cat exploiting the vacancy.

Revision pass: re-read the line aloud against the 200-character cap
and considered trimming "everything else" to "the rest" to buy room
for a fourth beat (a forwarded thread, a scheduled nap). Rejected:
three beats is the classic comic rhythm, a fourth would dilute the
sitting-on-it closer, and "everything else" carries the dismissive
shrug that "the rest" does not. The line stands as written; this
note records that the trim was weighed, not overlooked.
"""
import os
import sys

LINE = (
    "Hi, this is the cat. My human left me in charge of the inbox, so "
    "I've approved my own raise (two dinners), denied your meeting, "
    "and marked everything else read by sitting on it."
)

MIN_CHARS = 1
MAX_CHARS = 200
PRIMARY_DIR = "/output"
ENTRY_NAME = "entry.txt"


def validate_entry(text: str) -> str:
    """Return `text` unchanged if it meets the spec, else raise ValueError."""
    if not isinstance(text, str):
        raise ValueError(f"entry must be str, got {type(text).__name__}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS} characters"
        )
    # UTF-8 round-trip: encoding then decoding must reproduce the text exactly.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not survive a UTF-8 encode/decode round-trip")
    return text


def write_entry(text: str, directory: str) -> str:
    """Create `directory` if needed and write `text` as UTF-8; return the path."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_NAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def local_fallback_dir() -> str:
    """Directory used when /output is not writable (local test runs)."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main() -> int:
    entry = validate_entry(LINE)
    try:
        write_entry(entry, PRIMARY_DIR)
    except OSError:
        # Local fallback when /output is not writable.
        write_entry(entry, local_fallback_dir())
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
