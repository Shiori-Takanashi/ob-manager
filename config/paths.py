from pathlib import Path
from common.root import find_project_root

# ------ root ------ #

ROOT = find_project_root(Path(__file__)).resolve()

# ------ out ------ #

# outディレクトリ
OUT = ROOT / "out"
OUT.mkdir(exist_ok=True)

# outファイル
ABS_OUT_FILE = OUT / "abs_paths.txt"
REL_OUT_FILE = OUT / "rel_paths.txt"
