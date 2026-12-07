"""Entry program for the Astral Age Sprint competition.

Copies the pre-made stills sheet (keyframes.jpg) to the make.fun
output directory as entry.png and prints that path.

Standard library only.
"""

import os
import shutil
import sys

def main():
    out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg")
    if not os.path.isfile(src):
        sys.exit(f"keyframes.jpg not found beside main.py (looked in {src})")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    shutil.copyfile(src, out)
    size = os.path.getsize(out)
    if size == 0:
        sys.exit(f"entry.png was written empty at {out}")
    print(f"{out} ({size} bytes)")


if __name__ == "__main__":
    main()
