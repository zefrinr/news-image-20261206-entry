#!/usr/bin/env python3
"""News-image entry for make.fun — "Sum up 6 December's world news in
one image" (bounty news-image-20261206, $100 USDC).

The entry image is bundled in this repo as entry.png (1024x1024,
generated deterministically by gen_entry.py from the verified 6 Dec 2026
headlines in ENTRY-BRIEF.md). This program does no network access and
reads no clock: it copies the bundled image to /output/entry.png, so two
runs write byte-identical output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    sys.exit(main())
