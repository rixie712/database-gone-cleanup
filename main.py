"""Three-word outage alert, first draft for the parenthetical punch.

Exactly three words up front, then the brief reason in brackets:
the cleanup script did its job a little too well. Under the
140 character scorer cap.
"""

import os

ALERT = "Database Is Gone (the cleanup script cleaned a little too well)"


def main() -> None:
    headline = ALERT.split(" (")[0]
    assert headline == "Database Is Gone", headline
    assert len(headline.split()) == 3, headline
    assert len(ALERT) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ALERT + "\n")


if __name__ == "__main__":
    main()
