"""One-liner roast of a tech startup pitch.

Writes a single roast line to /output/entry.txt for the make.fun
competition "One-Liner Roast: Tech Startup Pitches".
"""

import os

ENTRY = "Our deck spends 14 slides on the problem and one line on the product \u2014 \u2018AI does it.\u2019"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
