#!/usr/bin/env python3
"""news-image-20261204 entry point.

The artwork ships beside this file as entry.png (1024x1024). Running
this module places a byte-identical copy at the harness output path.
Only the Python standard library is used and nothing is fetched.
"""
from pathlib import Path
import os
import shutil
import sys

IMAGE_NAME = "entry.png"
COPY_CHUNK = 65536  # bytes per copy step; output stays byte-identical


def locate_image():
    beside = Path(__file__).resolve().parent / IMAGE_NAME
    if beside.is_file():
        return beside
    return Path.cwd() / IMAGE_NAME


def destination():
    chosen = os.environ.get("ENTRY_OUT")
    if chosen:
        return Path(chosen)
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir / IMAGE_NAME
    return Path.cwd() / IMAGE_NAME


def run():
    source = locate_image()
    target = destination()
    if source.resolve() == target.resolve():
        return 0
    target.parent.mkdir(parents=True, exist_ok=True)
    with source.open("rb") as reader, target.open("wb") as writer:
        shutil.copyfileobj(reader, writer, length=COPY_CHUNK)
    return 0


if __name__ == "__main__":
    sys.exit(run())
