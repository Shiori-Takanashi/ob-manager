from pathlib import Path
from utils.converter import PathConverter
from utils.root import find_project_root

conv = PathConverter()
vault_root_win = v_root_win = r"C:\Users\ns69a\Documents\Obsidians\ALL-IN-ONE"
vault_root = Path(conv.win_to_wsl(vault_root_win))


project_root = find_project_root(Path(__file__)).resolve()


VAULT_ROOT: Path = vault_root
VAULT_BKUP: Path = vault_root.parent / "ObsidiansBackup"
PROJECT_ROOT: Path = project_root
SOURCE: Path = project_root / "source"

ABS_PATH_FILE: Path = SOURCE / "abs_paths.txt"
REL_PATH_FILE: Path = SOURCE / "rel_paths.txt"


DEV_INPUT_FILE: Path = SOURCE / "dev_input_file.md"
DEV_OUTPUT_FILE: Path = SOURCE / "dev_output_file.md"


EMOJIS = {
    1: "📢",
    2: "📍",
    3: "📖",  # 内容
    4: "📝",  # 詳細
}

FW = "　"
HW = " "


VAULT_BKUP.mkdir(exist_ok=True)
SOURCE.mkdir(exist_ok=True)
