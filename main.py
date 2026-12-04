"""Entry for make.fun 'Sum up 4 December's world news in one image'.

Writes the pre-made summary image to /output/entry.png.
Deterministic: same input bytes, same output bytes, no network,
no clock, no randomness.
"""

import os
import shutil

_HERE = os.path.dirname(os.path.abspath(__file__))
_SRC = os.path.join(_HERE, "entry.png")
_DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(_SRC, _DST)


if __name__ == "__main__":
    main()
