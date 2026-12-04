#!/usr/bin/env python3
"""Write the front-page image to /output/entry.png.

The artwork is pre-rendered deterministically from page.html; this
entrypoint copies the bundled bytes so every run is byte-identical.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote", DST, os.path.getsize(DST), "bytes")


if __name__ == "__main__":
    main()

# Deterministic by construction: a byte-identical copy, no rendering at run time.
