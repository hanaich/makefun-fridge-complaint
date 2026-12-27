"""Your Fridge's Funniest One-Line Complaint entry (make.fun).

Writes exactly one line (<=280 chars) to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

# Final line: fridge voice, three specific habits, heirloom twist last.
LINE = (
    "You open me 14 times a night like the leftovers might have ordered "
    "pizza, then eat crisps over the sink in the dark at 2 a.m. and put "
    "back one spoonful of rice like it's a family heirloom."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
