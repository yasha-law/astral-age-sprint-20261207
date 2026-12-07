"""Entry program for the Astral Age Sprint competition.

Copies the pre-made stills sheet (keyframes.jpg) to the make.fun
output directory as entry.png and prints that path.

Standard library only.
"""

import os
import shutil

out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg")
os.makedirs(os.path.dirname(out), exist_ok=True)
shutil.copyfile(src, out)
print(out)
