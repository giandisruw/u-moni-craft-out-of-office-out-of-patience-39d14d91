#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant that
has finally snapped after 10,000 absurd prompts, to /output/entry.txt.
The line was chosen by a pairwise judge tournament (Caffeine router and
Bansos Gratis gpt-6.2-astra as separate judges) over 12 candidate lines.
"""

import os

ENTRY = (
    "Thank you for your email. I am unavailable until further notice. "
    "My last prompt asked me to apologise to a printer. "
    "The printer accepted. I did not."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
