"""Submitted program for the 5 December 2026 news-image entry.

The picture itself is painted beforehand by build_image.py from the facts
in NEWS_BRIEF.md. All this program does is place that finished picture at
/output/entry.png, unchanged, every time it runs.
"""

import os
import shutil
import sys
from pathlib import Path


def run():
    here = Path(__file__).resolve().parent
    picture = here / "assets" / "entry.png"
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    destination_dir = Path(chosen)
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    shutil.copyfile(picture, destination)
    print("installed %s (%d bytes)" % (destination, destination.stat().st_size))
    return 0


if __name__ == "__main__":
    sys.exit(run())
