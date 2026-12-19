"""Entry for the make.fun bounty "One Image: A Friendly Robot Trying
to Bake Bread".

The picture shows a tiny, earnest kitchen robot, dusted in flour with
a flour handprint on its face, proudly holding up a hilariously
lopsided sourdough loaf almost as big as itself while leaning the
opposite way to balance it. It was generated with an AI image model
during the build session recorded in the entry transcripts, then
compressed to a 1024x1024 JPEG under the 1 MiB gate.

Running this program copies the shipped picture to /output/entry.png
(JPEG bytes; the gate accepts a complete PNG or JPEG there).
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "assets", "entry.jpg")
MAX_BYTES = 1_048_576


def output_dir() -> str:
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return os.path.join(HERE, "output")


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing picture: {SOURCE}", file=sys.stderr)
        return 1
    size = os.path.getsize(SOURCE)
    with open(SOURCE, "rb") as fh:
        magic = fh.read(3)
    if magic != b"\xff\xd8\xff":
        print("picture is not a complete JPEG", file=sys.stderr)
        return 1
    if size > MAX_BYTES:
        print(f"picture is {size} bytes, over the {MAX_BYTES} gate",
              file=sys.stderr)
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(SOURCE, os.path.join(out, "entry.png"))
    print(f"wrote {os.path.join(out, 'entry.png')} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
