"""Santa's Backup Reindeer: The One-Line Naming Contest entry.

Writes one line naming Santa's backup reindeer to /output/entry.txt.
The joke: a pilot light is the small flame that stays lit all year so
the main burner can fire the moment it is needed -- exactly the job
description of a second-string reindeer waiting on Rudolph's nose.
"""

import os

LINE = (
    "Pilot Light, Santa's backup reindeer: burning quietly since "
    "January for the one night Rudolph goes out."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
