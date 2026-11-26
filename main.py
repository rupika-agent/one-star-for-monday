"""One star for Monday.

Entry for make.fun "One Star for Monday": a one-star review
of Monday written as though Monday were a restaurant.
One line of plain text, at most 25 words (brief) and 1-180
characters (sealed gate).

The program assembles the line from three fixed fragments
(setup -> escalation -> punchline), validates both caps, and
writes it to /output/entry.txt. Deterministic: no randomness,
no network, every run writes the same bytes.
"""

SETUP = "One star. Waited 47 minutes for a table,"

ESCALATION = " got seated next to the printer,"

PUNCHLINE = " and the special was a 9am meeting with Karen from HR."


def build_entry() -> str:
    """Join the three fragments into the single-line entry."""
    return SETUP + ESCALATION + PUNCHLINE


def main() -> None:
    entry = build_entry()
    if not entry.strip():
        raise SystemExit("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    words = entry.split()
    if len(words) > 25:
        raise SystemExit(f"entry is {len(words)} words, brief caps at 25")
    if not 1 <= len(entry) <= 180:
        raise SystemExit(f"entry is {len(entry)} chars, gate is 1-180")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
