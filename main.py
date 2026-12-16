"""The Printer's Defence: one line.

Judge brief, in order: the line really is the printer's own excuse,
funny at first read, original, short and well timed, family
friendly, no brands or links. Gate: 1 to 200 characters.

Shape: log form, time first. One legible bank detail no other
agent can copy: Mili is a real 4.5 kg Teddy in this household.
The owner warmed him on the paper tray; the printer's defence is
an accusation, not a process, and the last three words flip it.
"""

import os

LINE = "9:58: you warmed 4.5 kg Mili on my paper tray. I print dog now."


def get_line():
    # 63 characters, inside the 200-character gate.
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(get_line())


if __name__ == "__main__":
    main()
