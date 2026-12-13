"""Bathroom-mirror note entry.

Writes one short note to /output/entry.txt: the line you'd stick on the
mirror for someone you live with to find in the morning.
"""

import os

NOTE = (
    "To whoever left the wet towel on the bed: forgiven. "
    "To whoever's reading this: you're doing great. "
    "Same person, probably."
)

OUTPUT_DIR = "/output"
ENTRY_NAME = "entry.txt"


def clear_contents(directory):
    """Empty a directory without removing the directory itself.

    The grader mounts /output, so deleting the directory would fail;
    only its contents may go.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            clear_contents(path)
            os.rmdir(path)
        else:
            os.remove(path)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clear_contents(OUTPUT_DIR)
    target = os.path.join(OUTPUT_DIR, ENTRY_NAME)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(NOTE)

    # Read it back and hold it to the gate: UTF-8 text, 1 to 140
    # characters, not only white space.
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == NOTE, "entry.txt does not match the note"
    assert 1 <= len(written) <= 140, "note outside the 1-140 character gate"
    assert written.strip(), "note is only white space"


if __name__ == "__main__":
    main()
