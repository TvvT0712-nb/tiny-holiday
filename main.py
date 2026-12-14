"""Name a Tiny Holiday for Today — make.fun entry.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it, at most 140 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Junk Drawer Amnesty Day: Open it, hold up one useless thing, "
    "pardon it aloud, and let it stay another year—no explanation required."
)

OUTPUT_PATH = "/output/entry.txt"


def entry_length():
    return len(ENTRY)


def write_entry(path=OUTPUT_PATH):
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_entry()
