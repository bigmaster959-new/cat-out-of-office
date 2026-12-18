"""A cat's out-of-office auto-reply, in at most 200 characters.

The joke is a chain of feline priorities: the human's return date is
mentioned only as a boundary on the cat's reign, "urgent" is treated
as a claim to be assessed rather than obeyed, and the final verb --
sat on -- is the most cat-like filing system there is.  Each beat is
kept separate below so the escalation (received, judged, sat on)
stays in the order that makes the last word land.
"""

from pathlib import Path

# Beat one establishes the auto-reply frame and the return date, the
# two things a real out-of-office message owes its reader, but frames
# the date as the end of the cat's term in charge.
OPENING = "Auto-reply: my human returns Monday; until then I'm in charge"

# Beat two demotes the sender's urgency to a mere allegation.  A cat
# does not triage; it evaluates, slowly, from a warm surface.
ASSESSMENT = "and your urgent email has been received, judged"

# Beat three is the punchline and the whole filing policy: whatever
# the email wanted, it is now underneath a cat.
VERDICT = "and sat on"


def assemble_entry():
    """Join the three beats into the single auto-reply line."""
    beats = [OPENING, ASSESSMENT, VERDICT]
    for beat in beats:
        if not beat or beat != beat.strip():
            raise ValueError(f"beat is empty or padded: {beat!r}")
        if beat.endswith("."):
            raise ValueError(f"beat carries its own full stop: {beat!r}")
    return ", ".join(beats) + "."


def check_entry(text):
    """Refuse anything that is not one clean line inside 200 chars."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, limit is 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry spacing must be clean single spaces")
    if "Auto-reply" not in text or "human" not in text:
        raise ValueError("entry must read as a cat's auto-reply")
    if not text.endswith("sat on."):
        raise ValueError("entry must end on the punchline")
    return text


def main():
    entry = check_entry(assemble_entry())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    return 0


raise SystemExit(main())
