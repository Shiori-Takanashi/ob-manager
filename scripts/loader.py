from pathlib import Path
from config.settings import DEV_INPUT_FILE
# from typing import GeneratorDEF_INPUT_FILE


def generate_line_from_mdpath(mdpath: Path = DEV_INPUT_FILE):
    with open(mdpath, "r", encoding="utf8") as f:
        while True:
            line = f.readline()
            if not line:
                break
            if line:
                line = line.strip("\n")
                yield line
            else:
                continue


def load_text_from_mdpath(mdpath: Path = DEV_INPUT_FILE) -> str:
    return mdpath.read_text(encoding="utf-8")


def generate_text_from_mdpaths(mdpaths: Path = DEV_INPUT_FILE):
    for mdpath in mdpaths:
        text = load_text_from_mdpath(mdpath)
        yield text
