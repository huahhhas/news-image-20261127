"""Place the 27 November 2026 front page where the grader expects it.

The picture was drawn for this bounty and sits beside this file as
entry.png. Running this program puts an exact copy of it in the
grader's output folder. It reads nothing from anywhere else and it
never touches the network, so two runs always leave identical bytes.
"""

from os import environ, makedirs
from pathlib import Path
from shutil import copyfile

IMAGE = "entry.png"
FALLBACK_FOLDER = "/output"


def source_path():
    return Path(__file__).resolve().parent / IMAGE


def destination_path():
    folder = environ.get("MAKEFUN_OUTPUT_DIR") or FALLBACK_FOLDER
    makedirs(folder, exist_ok=True)
    return Path(folder) / IMAGE


def run():
    origin = source_path()
    target = destination_path()
    copyfile(origin, target)
    if origin.stat().st_size != target.stat().st_size:
        raise ValueError("copied image size differs from the original")


# The grader runs this file as a script; executing it here places the image.
run()
