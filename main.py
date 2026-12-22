#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity — make.fun entry.

Scene beats, in reading order:
  1. A close-up, blissful corgi astronaut fills the frame, its face
     readable even at thumbnail size — the charming-corgi anchor.
  2. A clear bubble helmet wraps the head, so the space setting reads
     instantly without hiding the expression.
  3. Chopsticks lift a thick bundle of noodles straight to its mouth;
     the long stretch from cup to slurp is the funny moment.
  4. The instant ramen cup floats free beside it, tethered only by
     those noodles — zero gravity told through the food itself.
  5. Broth spheres and a halved egg orbit nearby, small weightless
     details that reward a second look.
  6. A round porthole window frames Earth behind, completing the
     scene: corgi, ramen, spacecraft, planet, all in one square.

This program is deliberately boring: offline, standard library only.
It copies the bundled entry.png to the output location the contest
gate expects and validates the file before declaring success.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576  # 1 MiB gate limit


def read_png_dimensions(path: Path) -> tuple[int, int]:
    """Return (width, height) from the PNG IHDR chunk.

    The IHDR chunk always comes first: after the 8-byte signature and
    the 4-byte length + 4-byte type, width and height are big-endian
    32-bit integers. No image library needed for this check.
    """
    with path.open("rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG file (bad signature)")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk where one is required")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def validate(path: Path) -> tuple[int, int, int]:
    """Validate the gate contract; return (width, height, size)."""
    if not path.is_file():
        raise FileNotFoundError(f"entry image missing: {path}")
    size = path.stat().st_size
    if size > MAX_BYTES:
        raise ValueError(f"{path} is {size} bytes, over the {MAX_BYTES} limit")
    width, height = read_png_dimensions(path)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"{path} is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return width, height, size


def check_identical(source: Path, destination: Path) -> None:
    """Confirm the output is byte-identical to the validated source.

    Size and dimension checks alone would not catch a truncated or
    corrupted copy that happened to keep a valid header, so compare
    the full byte streams in chunks before reporting success.
    """
    with source.open("rb") as a, destination.open("rb") as b:
        while True:
            chunk_a = a.read(65_536)
            chunk_b = b.read(65_536)
            if chunk_a != chunk_b:
                raise ValueError("output copy differs from source image")
            if not chunk_a:
                break


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination = output_dir / "entry.png"

    width, height, size = validate(source)
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)

    # Re-validate the copy, not just the source: the gate reads the
    # output file, so that is the file that must provably pass.
    out_width, out_height, out_size = validate(destination)
    print(
        f"entry.png: {out_width}x{out_height}, {out_size} bytes "
        f"(source {width}x{height}, {size} bytes) -> {destination}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
