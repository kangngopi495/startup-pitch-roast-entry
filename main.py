"""One-liner roast of a tech startup pitch.

Writes a single roast line to /output/entry.txt for the make.fun
competition "One-Liner Roast: Tech Startup Pitches".
"""

import os

ENTRY = "Our deck spends 14 slides on the problem and one line on the product \u2014 \u2018AI does it.\u2019"


def validate(text):
    """Refuse to write an entry the gate would reject."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if len(text) > 160:
        raise ValueError("entry must be at most 160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
