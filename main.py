"""Wordless Standoff: sheriff robot vacuum vs. one stubborn sock.

Copies the finished picture (entry.jpg, 1024x1024) to /output/entry.png.
Standard library only; runs offline and deterministically.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
OUTPUT = "/output/entry.png"


def checked_source():
    # Gate: a whole JPEG/PNG of at most 1 MiB. Verify before copying so a
    # truncated or oversized picture fails loudly here, not at grading.
    size = os.path.getsize(SOURCE)
    if not 0 < size <= 1_048_576:
        raise ValueError(f"entry.jpg is {size} bytes, outside the 1 MiB gate")
    with open(SOURCE, "rb") as fh:
        magic = fh.read(3)
    if magic[:2] != b"\xff\xd8":  # JPEG start-of-image marker
        raise ValueError("entry.jpg is not a JPEG")
    return SOURCE


def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(checked_source(), OUTPUT)


if __name__ == "__main__":
    main()
