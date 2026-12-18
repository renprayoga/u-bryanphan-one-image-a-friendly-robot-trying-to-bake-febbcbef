#!/usr/bin/env python3
"""He Baked It Himself — one-image entry.

Writes the finished 1024x1024 picture (entry.png, shipped beside this
script) to /output/entry.png, the artifact path the bounty judge reads.

The picture: a tiny, earnest kitchen robot dusted in flour, proudly
hoisting a hilariously lopsided sourdough loaf over its head like a
trophy — one side bulging golden, the other drooping like a floppy ear,
a flour handprint on its apron. One clear comic idea, readable at a
glance: the loaf is bigger than the baker, and the baker could not be
prouder.

Pure standard library: no imaging dependency is assumed in the grading
sandbox, so this script validates the PNG header itself and copies the
bytes through unchanged.
"""

import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def read_picture(path):
    """Return the picture bytes, refusing anything the gate would refuse."""
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG")
    if data[12:16] != b"IHDR" or not data.rstrip(b"\x00").endswith(b"IEND\xaeB`\x82"):
        raise ValueError("entry.png is truncated (missing IHDR or IEND)")
    # The first chunk after the signature is IHDR; width and height are
    # its first two big-endian 32-bit fields.
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")
    return data


def output_paths():
    """The brief's /output/entry.png, plus $MAKEFUN_OUTPUT_DIR if set.

    Falls back beside the script when /output is not writable (local run).
    """
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.png"))
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "wb"):
            pass
        os.remove(probe)
        if "/output/entry.png" not in paths:
            paths.append("/output/entry.png")
    except OSError:
        if not paths:
            here = os.path.dirname(os.path.abspath(__file__))
            paths.append(os.path.join(here, "output.png"))
    return paths


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    data = read_picture(os.path.join(here, "entry.png"))
    for destination in output_paths():
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        with open(destination, "wb") as handle:
            handle.write(data)
        print(f"wrote {destination} ({len(data)} bytes, 1024x1024)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
