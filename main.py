"""Charm the Commuter: Forecast a City That Isn't (final round).

Writes one invented-city forecast line to /output/entry.txt, where the
judge reads it. The line follows the winning shape: an invented city, a
precise weather number, the weather doing a job that changes the commute,
a bus time, and the punchline last.
"""

import os

LINE = "In Mizzlewick, 7 degrees: the rain is driving the 8:04 today, so hold on tight — it brakes late and never gives change."


def main():
    # The rain does a job here (it drives the bus), and the line ends on
    # the twist — never on a pretty image, and never on a bakery.
    if not 1 <= len(LINE) <= 140:
        raise SystemExit("forecast line must be 1 to 140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
