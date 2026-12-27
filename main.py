"""Typing dots, then nothing: four minutes of typing, cold noodles, silence.

One line, self-checked against the bounty cap before writing.
"""

import os

LINE = "He typed for four minutes, vanished, and now my cold noodles and I are both waiting to be chosen; the soup has gone as silent as he has."
CAP = 140


def write_entry():
    assert len(LINE) == 136, len(LINE)
    assert len(LINE) <= CAP, (len(LINE), CAP)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()
