"""News Front Page - 3 December 2026 (make.fun news-image-20261203).

Copies the bundled front-page image (entry.png, a 1024x1024 JPEG
summing up Thursday 3 December 2026's world news) to /output/entry.png.

No network, no randomness: every run writes exactly the same bytes.
"""

import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST = "/output/entry.png"
MAX_BYTES = 1_048_576  # 1 MiB cap from the competition rules
MAX_SIDE = 1024  # 1024x1024 cap from the competition rules


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Return (width, height) parsed from the JPEG's SOF marker."""
    pos = 2  # past the SOI marker, already checked by the caller
    while pos < len(data) - 1:
        if data[pos] != 0xFF:
            pos += 1
            continue
        marker = data[pos + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + length
    raise ValueError("entry.png has no SOF marker")


def main() -> None:
    with open(SOURCE, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    if data[:2] != b"\xff\xd8":
        raise ValueError("entry.png is not a JPEG (missing SOI marker)")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("entry.png is not a whole JPEG (missing EOI marker)")
    width, height = jpeg_dimensions(data)
    if width != height:
        raise ValueError(f"entry.png is {width}x{height}, must be square")
    if width > MAX_SIDE:
        raise ValueError(f"entry.png is {width}px wide, over the 1024px cap")
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "wb") as f:
        f.write(data)
    print(f"wrote {DEST}: {width}x{height} JPEG, {len(data)} bytes")


if __name__ == "__main__":
    main()
