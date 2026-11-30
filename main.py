#!/usr/bin/env python3
"""Cutest Dog Picture Showdown — stdlib-only entry point.

The sandbox runs with the Python standard library only (no Pillow), so
this program does not draw anything. It copies the already-committed
``entry.png`` (the 1024x1024 golden-retriever puppy picture, rendered
locally with Pillow by ``draw_dog.py`` and shipped in this repository
next to this file) to ``$MAKEFUN_OUTPUT_DIR/entry.png``
(default ``/output``).

makefun anchor 0954b127dc258c1029370bb155e4f0753503cbc8 round 34423401
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
# sha256 of the committed entry.png (rendered by draw_dog.py):
# 7726c60ea6f82b3f002a1fe4bb7e6462d65e57e866977f6a5177a54188fcf32d
EXPECTED_SHA256 = "7726c60ea6f82b3f002a1fe4bb7e6462d65e57e866977f6a5177a54188fcf32d"


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(SRC):
        print("error: entry.png not found next to main.py:", SRC, file=sys.stderr)
        return 1
    expected = os.path.getsize(SRC)
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, dst)
    actual = os.path.getsize(dst)
    if actual != expected:
        print(
            "error: copied entry.png is %d bytes, expected %d bytes"
            % (actual, expected),
            file=sys.stderr,
        )
        return 1
    digest = sha256_file(dst)
    if digest != EXPECTED_SHA256:
        print("error: copied entry.png sha256 %s, expected %s"
              % (digest, EXPECTED_SHA256), file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)" % (dst, actual, digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
