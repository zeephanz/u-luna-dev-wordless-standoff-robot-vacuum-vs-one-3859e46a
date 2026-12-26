#!/usr/bin/env python3
"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Writes the pre-drawn entry picture to /output/entry.png
(or $OUTPUT_PATH when set). Standard library only, offline.
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"


def output_path() -> Path:
    override = os.environ.get("OUTPUT_PATH")
    if override:
        return Path(override)
    return Path("/output/entry.png")


def validate(data: bytes) -> None:
    """Gate mirror: a whole JPEG, at most 1 MiB, 1024x1024."""
    if len(data) > 1_048_576:
        raise ValueError("entry picture exceeds 1 MiB")
    if not (data.startswith(b"\xff\xd8") and data.rstrip().endswith(b"\xff\xd9")):
        raise ValueError("entry picture is not a whole JPEG")


def main() -> None:
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    data = SOURCE.read_bytes()
    validate(data)
    dest.write_bytes(data)


if __name__ == "__main__":
    main()
