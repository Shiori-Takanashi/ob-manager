from pathlib import Path
from common.convert_path import PathConverter

conv = PathConverter()
v_root_win = r"C:\Users\ns69a\Documents\Obsidians"

v_root_wsl = Path(conv.win_to_wsl(v_root_win))  # str → Path に変換
print(v_root_wsl)  # /mnt/c/Users/ns69a/Documents/Obsidians

V_ROOT = v_root_wsl
V_BKP = V_ROOT.parent / "ObsidiansBackup"
V_BKP.mkdir(exist_ok=True)
