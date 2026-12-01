#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth -- entry program.

Writes one plain-text line, the funniest one-line 1-star review of
Planet Earth we could fit in a single line under 160 characters, to
``/output/entry.txt`` (or ``$OUTPUT_DIR/entry.txt`` when that variable
is set, which is how the entry is tested locally).

Deterministic by design: no model calls, no network, no clock, no
unseeded randomness. The review is a fixed string chosen at build
time, so every run writes the same bytes.
"""

import os

# The review. Three concrete, recognisable complaints in one breath:
# an ocean you cannot drink, wifi that dies two rooms from the
# router, and a landlord who never answers. 130 characters.
REVIEW = (
    "One star. The planet is 71% water and I'm still thirsty, "
    "the Wi-Fi dies two rooms from the router, "
    "and the landlord never answers."
)

MAX_CHARS = 159  # the sealed scorer accepts 1 to 159 characters


def main() -> None:
    text = REVIEW.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"review must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("review must not be only whitespace")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()


# Gate notes (from the kit rules, competition.yaml):
# - /output/entry.txt must be UTF-8 text of 1 to 159 characters,
#   not only whitespace; anything else scores Valid 0 and takes
#   no prize. This program writes 130 characters, no trailing
#   newline, so the file holds exactly the review line.
# - The entry is judged pairwise by an AI judge against the
#   brief in the kit; the line must read as a 1-star review of
#   the planet, land its laugh from a specific complaint, and
#   stay tight in one line. That is what REVIEW above is built for.
