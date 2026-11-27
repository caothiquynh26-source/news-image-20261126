#!/usr/bin/env python3
"""make.fun entry: sum up 26 November's world news in one image.

Writes the pre-rendered entry.png (1024x1024, under 1 MiB) that sits
next to this file to /output/entry.png. Standard library only, no
network, no randomness: two runs write identical bytes.
"""
import hashlib
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join("/output", "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576


def main():
    data = open(SRC, "rb").read()
    if data[:8] != PNG_MAGIC:
        raise SystemExit("entry.png is not a valid PNG file")
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    out = open(DST, "rb").read()
    digest = hashlib.sha256(out).hexdigest()
    if digest != hashlib.sha256(data).hexdigest():
        raise SystemExit("output differs from source")
    print("wrote %s (%d bytes, sha256 %s)" % (DST, len(out), digest))


if __name__ == "__main__":
    main()
