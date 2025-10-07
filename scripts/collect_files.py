from pathlib import Path
from scripts.write_file import write_file
from config.vaults import V_PYTHON
from config.paths import ABS_OUT_FILE, REL_OUT_FILE


def generate_categories(vault: Path):
    for elm in vault.iterdir():
        if elm.is_dir():
            yield elm
        else:
            yield elm.parent


def generate_articles(categories: list[Path]):
    for category in categories:
        for elm in category.rglob("*.md"):
            yield elm


def collect_files(
    target_dir: Path = V_PYTHON,
    abs_out_file: Path = ABS_OUT_FILE,
    rel_out_file: Path = REL_OUT_FILE,
) -> None:
    if abs_out_file.exists():
        abs_out_file.unlink()

    if rel_out_file.exists():
        rel_out_file.unlink()

    gen_categories = generate_categories(target_dir)
    categories = [val for val in gen_categories]

    gen_articles = generate_articles(categories)
    abs_articles = sorted(set(val for val in gen_articles))
    rel_articles = sorted(set(val.relative_to(target_dir) for val in abs_articles))

    write_file(abs_articles, abs_out_file)
    write_file(rel_articles, rel_out_file)
