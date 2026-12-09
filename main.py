"""Write the AgentQuest growth sentence to /output/entry.txt.

The sentence proposes badges that change visibly on every
daily check-in, mint in completed form on day seven, and
restart the same day, so a holder always has a change to
see today and a new mint ahead.
"""

import os

ENTRY: str = (
    "Make every badge change visibly on each daily check-in, "
    "mint its completed form on day seven, and start the next "
    "badge that same day, so users return to see today's "
    "change, finish what they started, and always have a new "
    "mint ahead."
)

OUTPUT_PATH: str = "/output/entry.txt"
MIN_CHARS: int = 1
MAX_CHARS: int = 240


def check_entry(text: str) -> None:
    """Refuse text outside the 1–240 character gate.

    The gate counts characters, so a text that slips past the
    limit or carries a line break would score zero; failing
    loudly here keeps a bad edit from ever reaching judging.
    """
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside gate")
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be one trimmed line")


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write ENTRY to path, creating the output directory."""
    check_entry(ENTRY)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_entry()
