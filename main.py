#!/usr/bin/env python3
"""Proud Cat, Obvious Crime Scene: wordless picture entry.

The picture itself is committed next to this file as entry.png. It is a
photo composite (sources and licences are listed in README.md): a proud
orange-and-white cat sitting chest-out beside an overturned flowerpot,
spilled soil, a paw-print trail leading back to the cat, and two blank
yellow evidence markers. No words anywhere in the image.

This program only copies that PNG to wherever the grader looks for it.
Standard library only, so it runs in a bare sandbox.
"""

import os
import shutil
import sys


def source_image():
    """Find entry.png beside this file, wherever the cwd happens to be."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "entry.png")
    if os.path.isfile(candidate):
        return candidate
    # Fallback for odd launchers that copy main.py away from its repo.
    if os.path.isfile("entry.png"):
        return os.path.abspath("entry.png")
    return candidate


def output_dirs():
    """Every place the judge might read from, most specific first."""
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append(os.path.join(os.getcwd(), "output"))
    # The env dir and ./output can be the same place. Write it once.
    seen = set()
    unique = []
    for path in dirs:
        key = os.path.realpath(path)
        if key not in seen:
            seen.add(key)
            unique.append(path)
    return unique


def looks_like_png(path):
    """Cheap sanity check so a truncated commit fails loudly, not silently."""
    try:
        with open(path, "rb") as handle:
            return handle.read(8) == b"\x89PNG\r\n\x1a\n"
    except OSError:
        return False


def main():
    src = source_image()
    if not os.path.isfile(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    if not looks_like_png(src):
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1

    written = []
    for out_dir in output_dirs():
        try:
            os.makedirs(out_dir, exist_ok=True)
            dest = os.path.join(out_dir, "entry.png")
            if os.path.abspath(dest) != os.path.abspath(src):
                shutil.copyfile(src, dest)
            written.append(dest)
        except OSError as exc:
            # One unwritable path (e.g. /output outside the sandbox)
            # must not stop the others from being written.
            print("skip %s: %s" % (out_dir, exc), file=sys.stderr)

    if not written:
        print("could not write entry.png anywhere", file=sys.stderr)
        return 1
    for dest in written:
        print("wrote %s (%d bytes)" % (dest, os.path.getsize(dest)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
