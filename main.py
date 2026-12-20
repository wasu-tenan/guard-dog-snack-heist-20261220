"""World's Worst Guard Dog: The Snack Heist.

Writes the wordless heist picture shipped beside this file to the
grader's output folder as entry.png. The picture shows one proud,
clueless guard dog holding a stool steady while a smug raccoon
fills a sack with pretzels, cookies, cheese, sausages and a cupcake.
"""

import os
import shutil


def output_dir():
    """Return the folder the grader collects the entry from."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_picture(path):
    """Fail loudly if the shipped picture is missing or not a PNG."""
    with open(path, "rb") as handle:
        magic = handle.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    size = os.path.getsize(path)
    if size > 1024 * 1024:
        raise ValueError("entry.png is over the 1 MiB gate")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    check_picture(source)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    # Copy through a temporary name so a half-written picture is
    # never what the grader picks up.
    staging = target + ".part"
    shutil.copyfile(source, staging)
    os.replace(staging, target)


if __name__ == "__main__":
    main()
