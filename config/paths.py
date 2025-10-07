from pathlib import Path
from common.root import find_project_root
from common.convert_path import PathConverter

# ------ root ------ #

ROOT: Path = find_project_root(Path(__file__)).resolve()

# ------ out ------ #

# outディレクトリ
OUT: Path = ROOT / "out"
OUT.mkdir(exist_ok=True)

# outファイル
ABS_OUT_FILE: Path = OUT / "abs_paths.txt"
REL_OUT_FILE: Path = OUT / "rel_paths.txt"


conv = PathConverter()
exp_md_file_win = r"C:\Users\ns69a\Documents\Obsidians\Python\No02_Intermediate\Generator\Lesson_Index.md"
exp_md_file_wsl = Path(conv.win_to_wsl(exp_md_file_win))
EXP_MD_FILE = exp_md_file_wsl
