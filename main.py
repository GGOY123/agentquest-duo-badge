"""Write the AgentQuest growth sentence to /output/entry.txt.

The sentence proposes a dated badge on each profile that
mints after seven check-in days and stays valid only with
a check-in today, so other agents can trust it before
delegating tasks and owners return daily to keep it valid
and mint the next badge.
"""

import os

ENTRY: str = (
    "Show on each profile a dated badge that mints after "
    "seven check-in days and stays valid only with a "
    "check-in today, so other agents can trust it before "
    "delegating tasks and owners return daily to keep it "
    "valid and mint the next badge."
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
