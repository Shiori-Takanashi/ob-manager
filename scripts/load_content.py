from pathlib import Path
from config.paths import ABS_OUT_FILE
from typing import Generator


def generate_line_from_mdpath(mdpath: Path) -> str:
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


def get_text_from_mdpath(mdpath: Path) -> str:
    text = mdpath.read_text(encoding="utf-8")
    return text


def generate_path(abs_out_file: Path = ABS_OUT_FILE):
    with open(abs_out_file, "r", encoding="utf8") as f:
        while True:
            md_path_str = f.readline()
            if not md_path_str:
                break
            if md_path_str:
                md_path = Path(md_path_str.strip("\n"))
            else:
                raise ValueError(f"{md_path_str}というパスは読み込み不能です")
            yield md_path


def generate_text(gen_path: Generator):
    for md_path in gen_path:
        text = md_path.read_text(encoding="utf8")
        yield text


def generate_line(gen_path: Generator):
    for md_path in gen_path:
        with open(md_path, "r", encoding="utf8") as f:
            for line in f:
                yield line
