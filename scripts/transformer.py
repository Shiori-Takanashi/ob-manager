from pathlib import Path
from typing import Generator


def transform_lines(mdfile: Path, gen: Generator) -> list[str]:
    lines = []
    for line in gen:
        lines.append(line)
    return lines
