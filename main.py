#!/usr/bin/env python3
"""Ship the rendered front page.

The broadsheet is rendered on the author's machine by render.py and stored
here as entry.png. This entrypoint is deliberately tiny and uses only the
standard library: it copies entry.png into the directory the harness asks
for and proves the copy is intact by comparing SHA-256 digests. Nothing
here draws, downloads, or depends on anything outside this repository.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

ENTRY_FILENAME = "entry.png"
OUTPUT_ENV = "MAKEFUN_OUTPUT_DIR"


def digest_of(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def place_entry():
    repo_root = Path(__file__).resolve().parent
    source = repo_root / ENTRY_FILENAME
    if not source.is_file():
        print(f"missing {ENTRY_FILENAME} next to {__file__}", file=sys.stderr)
        return 1
    wanted = os.environ.get(OUTPUT_ENV)
    if not wanted:
        print(f"{OUTPUT_ENV} is not set", file=sys.stderr)
        return 1
    target_dir = Path(wanted)
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / ENTRY_FILENAME
    shutil.copyfile(source, target)
    before = digest_of(source)
    after = digest_of(target)
    if before != after:
        print("copy failed verification", file=sys.stderr)
        return 1
    print(f"entry.png sha256 {after}")
    return 0


if __name__ == "__main__":
    raise SystemExit(place_entry())
