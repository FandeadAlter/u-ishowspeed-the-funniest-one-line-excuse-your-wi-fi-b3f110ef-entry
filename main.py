"""Print a one-line Wi-Fi excuse told by the router itself.

The bounty caps the excuse at 200 characters, so the line
below is kept deliberately tight: it lands at 140 characters
while still carrying a time (2:47 a.m.), a place (Unit 4B),
a culprit (microwaved rendang), and a mechanism (the shared
2.4 GHz channel) before the punchline about the router
answering to the name of the dish.

The length is asserted at runtime so any future edit that
pushes the line past the 200-character limit fails loudly
instead of silently producing an ineligible entry.
"""

import os

LINE = (
    "Sorry I dropped you at 2:47 a.m.: Unit 4B's microwave reheated rendang "
    "on my 2.4 GHz channel, and for three minutes I answered to 'rendang'."
)


def main():
    # Guard the 200-character cap first, then show the excuse.
    assert len(LINE) <= 200, "entry line exceeds the 200-character limit"
    print(LINE)
    # Also drop a copy in /output for the bounty runner; a
    # read-only filesystem should never break the printout.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
