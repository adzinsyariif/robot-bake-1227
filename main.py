#!/usr/bin/env python3
"""Copy the bundled entry image to /output/entry.png (stdlib only)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = "/output/entry.png"


def copy_bytes(src, dest):
    written = 0
    with open(src, "rb") as fin, open(dest, "wb") as fout:
        while True:
            chunk = fin.read(65536)
            if not chunk:
                break
            fout.write(chunk)
            written += len(chunk)
    return written


def main():
    src = os.path.join(HERE, "entry.png")
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    written = copy_bytes(src, DEST)
    if written != os.path.getsize(src):
        raise SystemExit("copy size mismatch")
    print(f"wrote {DEST} ({written} bytes)")


if __name__ == "__main__":
    main()
