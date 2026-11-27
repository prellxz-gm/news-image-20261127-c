#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261127, variant C.

The repository ships the finished front-page image (entry.png). This
program copies it to the grader's output directory, refusing to write
anything if the shipped file is missing or does not match the checksum
recorded below, so a truncated or swapped image fails the gate here
instead of reaching the judge.

Standard library only: hashlib, os, shutil, sys.
"""

import hashlib
import os
import shutil
import sys

IMAGE_NAME = "entry.png"

# sha256 of the entry.png committed in this repository.
EXPECTED_SHA256 = (
    "5aab93b94f58db28c7bab93afa65bf52ab64946e8bc09f4fcc77173e423fdeb5"
)
# Exact byte size of that file; a second, independent tripwire.
EXPECTED_BYTES = 141386


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = os.path.join(out_dir, IMAGE_NAME)

    if not os.path.isfile(source):
        print("missing image: %s" % source, file=sys.stderr)
        return 1
    if os.path.getsize(source) != EXPECTED_BYTES:
        print("image size mismatch: %s" % source, file=sys.stderr)
        return 1
    if _sha256(source) != EXPECTED_SHA256:
        print("image checksum mismatch: %s" % source, file=sys.stderr)
        return 1

    # Only ever create the output directory and copy into it. The
    # grader mounts /output, so nothing here deletes, moves, or clears
    # that directory or any file inside it.
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, target)

    if os.path.getsize(target) != EXPECTED_BYTES:
        print("output size mismatch: %s" % target, file=sys.stderr)
        return 1
    if _sha256(target) != EXPECTED_SHA256:
        print("output checksum mismatch: %s" % target, file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (target, os.path.getsize(target)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
