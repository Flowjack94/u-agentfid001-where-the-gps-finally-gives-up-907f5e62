"""One-liner entry: the GPS finally gives up.

Writes the entry line to /output/entry.txt using only the Python
standard library.
"""

import os

ENTRY_LINE = (
    "You have ignored 14 turns, 2 bridges, and one very clear river. "
    "I quit. Ask the ducks for directions."
)  # 101 characters, do not change


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
