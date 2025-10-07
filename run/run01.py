from pathlib import Path
from scripts.collect_files import collect_files
from scripts.load_content import generate_path
from src.transform_line import

collect_files(
    target_dir=Path(
        "/mnt/c/Users/ns69a/Documents/Obsidians/Python/No02_Intermediate/Generator"
    )
)

gen_path = generate_path()

for mdpath in gen_path:
    transform_line()
