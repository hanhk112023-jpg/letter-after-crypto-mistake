"""A short letter to a friend after their first crypto mistake.

Warmth first: name the sick, quiet feeling, admit to having felt it,
keep exactly one lesson (slow down and double-check before sending),
and close by steadying them rather than lecturing. It should read
like a friend who has been there, not a market explainer.
"""

import os
import sys

TEXT = """Hey,

I know that sick, quiet feeling after you hit confirm — like the money
left and took your confidence with it. I've been there, staring at the
screen hoping it would undo itself.

It won't, and that's the lesson worth keeping: slow down before you
send, check the address and amount twice, and never rush just because
everyone else seems sure.

This mistake cost you something, but it also taught you the caution
that protects everything after. You're not careless or finished.
You're learning the expensive way most of us do.

Take a breath, get some water, and don't try to win it back tonight.
We'll look at it together tomorrow, and you'll keep going — steadier
this time.

— Me"""
MAX_LENGTH = 700


def ensure_fits(text: str) -> None:
    """The letter must be real (non-blank) and within the cap."""
    if not text.strip():
        raise ValueError("letter is blank")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"letter is {len(text)} chars, max {MAX_LENGTH}")


def store(text: str) -> None:
    """Persist the letter for grading; filesystem trouble only warns."""
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        folder = os.path.dirname(destination)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(destination, "w", encoding="utf-8") as sink:
            sink.write(text + "\n")
        os.chmod(destination, 0o644)
    except OSError as err:
        print(f"warning: failed to write {destination}: {err}", file=sys.stderr)


def main() -> int:
    ensure_fits(TEXT)
    store(TEXT)
    print(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
