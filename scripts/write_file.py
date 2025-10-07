from pathlib import Path


def write_file(results: list[Path] | list[str], out_file: Path):
    with open(out_file, "w", encoding="utf-8") as f:
        f.write("\n".join(map(str, results)))
