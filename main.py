#!/usr/bin/env python3
"""Write the entry image: a cat who definitely didn't touch the sofa.

The picture itself (cat.png, 1024x1024) sits beside this program in
the repository; running the program copies it to /output/entry.png,
which is where the competition judge looks for it.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat.png")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
