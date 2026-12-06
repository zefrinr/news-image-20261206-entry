#!/usr/bin/env python3
"""Deliver the bundled front-page image for the make.fun news-image entry.

The entry image ships alongside this script as entry.png. Running this
script places an exact copy at /output/entry.png, which is where the
grader looks for it.

Nothing here is random, time-dependent, or fetched from the network:
the same input always produces the same output bytes.
"""

from pathlib import Path
import shutil
import sys


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    target_dir = Path("/output")
    target = target_dir / "entry.png"

    if not source.is_file():
        print(f"missing bundled image: {source}", file=sys.stderr)
        return 1

    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
