"""The Dinner Table Argument Line.

Writes one sharp, funny sentence stating an unpopular food opinion
(at most 180 characters, about 25 words) to /output/entry.txt.
"""

import os

ENTRY = (
    "A sandwich cut straight across tastes exactly the same as one cut "
    "diagonally \u2014 the diagonal is just geometry cosplaying as "
    "flavour."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
