#!/usr/bin/env python3
"""news-image-20261204 entrypoint (acct076).

The entry is a pre-rendered 1024x1024 newspaper front page for Friday
4 December 2026 (42 stories, 15 drawn heroes, 27 in brief, numbered
world map). This script is only the delivery step: it places a copy of
the bundled ``entry.png`` where the grader looks for output, then
confirms the copy byte-for-byte before exiting 0.

Stdlib only. It never writes inside the repository itself: the target
directory comes from MAKEFUN_OUTPUT_DIR when set, otherwise a fresh
folder under the system temp directory.
"""

import hashlib
import os
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
REPO_DIR = Path(__file__).resolve().parent


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def pick_output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    base = Path(os.environ.get("TMPDIR", "/tmp"))
    return base / "news-image-20261204-acct076-out"


def run():
    source = REPO_DIR / IMAGE_NAME
    if not source.is_file():
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1
    target_dir = pick_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / IMAGE_NAME
    data = source.read_bytes()
    if not data.startswith(PNG_MAGIC):
        print("error: entry.png is not a PNG file", file=sys.stderr)
        return 1
    target.write_bytes(data)
    if sha256_of(target) != sha256_of(source):
        print("error: copied entry.png does not match the source",
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)"
          % (target, len(data), sha256_of(target)[:16]))
    return 0


if __name__ == "__main__":
    sys.exit(run())
