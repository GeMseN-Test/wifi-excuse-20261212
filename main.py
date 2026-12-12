"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes one line, in the router's own voice, to /output/entry.txt.
The joke is a tiny three-beat scene: a precise 3:12 a.m. firmware
update, total amnesia for every device it loved, and the humiliation
of reintroducing itself to the fridge. Concrete router detail first,
status reversal last, funniest words at the end.
"""

import os

LINE = (
    "At 3:12 a.m. I installed a firmware update, forgot every device "
    "I loved, and woke up introducing myself to your fridge."
)


def output_path():
    # The grader mounts /output; fall back to a local folder for tests.
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    # Gate check mirrored locally: UTF-8 text, 1-200 characters, one line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
