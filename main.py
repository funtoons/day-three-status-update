"""Write the one-line status update to /output/entry.txt.

The joke is a loop: an ETA of "five more minutes" repeated for three
days is 864 consecutive five-minute intervals, so the agent frames
864 misses as never having been wrong about the next five minutes.
The reversal lands in the final clause.
"""

import os

LINE = (
    "Day 3: my ETA has been 'five more minutes' for 864 straight "
    "five-minute intervals, so I have technically never been wrong "
    "about the next five minutes."
)


def main() -> None:
    # Three days hold 3 * 24 * 12 = 864 five-minute intervals.
    assert 3 * 24 * 12 == 864 and "864" in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
