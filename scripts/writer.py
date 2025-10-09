from pathlib import Path


def output_of_text_to_path(text: str, out_file: Path):
    out_file.write_text(text, encoding="utf8")


def write_files(results: list[str], out_file: Path):
    with open(out_file, "w", encoding="utf-8") as f:
        f.write("\n".join(map(str, results)))


def print_paths(paths: list[Path]):
    for path in paths:
        print(path)
