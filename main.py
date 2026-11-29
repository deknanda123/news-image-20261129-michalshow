#!/usr/bin/env python3
"""Write the 29 November 2026 news image to the output directory.

The entry image is shipped in this repository as entry.png. This
program copies it to MAKEFUN_OUTPUT_DIR (default /output) as
entry.png, using only the Python standard library and no network.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if "--help" in sys.argv or "-h" in sys.argv:
        print("usage: main.py [--help]")
        print("Copies entry.png to $MAKEFUN_OUTPUT_DIR/entry.png")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(SOURCE):
        print("entry.png missing from repository", file=sys.stderr)
        return 1
    shutil.copyfile(SOURCE, dest)
    before = sha256_of(SOURCE)
    after = sha256_of(dest)
    if before != after:
        print("copy mismatch: sha256 differs", file=sys.stderr)
        return 1
    print(f"wrote {dest} sha256={after}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
