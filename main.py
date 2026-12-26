import os
import shutil
import struct
from pathlib import Path

SOURCE = Path(__file__).with_name("entry.jpg")
MAX_BYTES = 1_048_576
SIDE = 1024


def jpeg_size(data):
    assert data[:2] == b"\xff\xd8"
    i = 2
    while i < len(data) - 9:
        assert data[i] == 0xFF
        marker = data[i + 1]
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        i += 2 + length
    raise AssertionError("no JPEG frame header")


def main():
    data = SOURCE.read_bytes()
    assert 0 < len(data) <= MAX_BYTES
    assert jpeg_size(data) == (SIDE, SIDE)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, out)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
