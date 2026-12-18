"""Night Shift Operator mission patch entry.

Copies the committed patch artwork (asset.png, 1024x1024) to
entry.png in the output directory. Stdlib only, no network,
repository treated as read-only.
"""

import os
import shutil
import sys


def output_dir():
    """MAKEFUN_OUTPUT_DIR when set and non-empty, else /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return chosen if chosen else "/output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "asset.png")
    if not os.path.isfile(source):
        raise SystemExit("asset.png missing beside main.py")
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    if os.path.lexists(dest):
        os.remove(dest)
    shutil.copyfile(source, dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
