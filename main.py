"""A toaster's one-line excuse for cremating breakfast (<=160 chars).

The joke lands on a specific, accumulated grudge rather than a generic
apology: the dial was cranked to seven (the maximum, a deliberate act),
the crumb tray was never emptied (long-term neglect), and the sourdough
paid for both. The turn in the second half reframes the burnt toast not
as a malfunction but as premeditated revenge -- the toaster is not sorry,
it is settling a score. That shift from appliance to aggrieved party,
in a single line, is the whole entry.
"""

import os

# The entry itself. Kept verbatim: one sentence, well under the limit.
LINE = (
    "You cranked me to seven, never emptied my crumb tray, and now you're "
    "surprised I cremated your sourdough? That wasn't breakfast, that was revenge."
)

# The bounty asks for a one-line excuse of at most 160 characters.
MAX_CHARS = 160


def main() -> None:
    """Validate the line, then write it to /output/entry.txt for judging."""
    # Fail loudly rather than submit an over-long line if LINE ever changes.
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit is {MAX_CHARS}"
    assert "\n" not in LINE, "the excuse must stay on a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
