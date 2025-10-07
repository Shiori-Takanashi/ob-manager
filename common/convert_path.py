import re
import subprocess


class PathConverter:
    """
    WSL上で動作する前提の、Windowsパス→WSLパス変換クラス。
    """

    _re_drive = re.compile(r"^[A-Za-z]:[\\/]")
    _re_windows_forbidden = re.compile(r'[<>:"|?*]')

    @staticmethod
    def is_windows_path(path: str) -> bool:
        if not path:
            return False
        return bool(re.match(r"^[A-Za-z]:", path))

    def win_to_wsl(self, windows_path: str, absolute: bool = True) -> str:
        """WindowsパスをWSLパスに変換"""
        if not self.is_windows_path(windows_path):
            raise ValueError("Windowsパス形式として不適切です。")

        flags = ["-u"]
        if absolute:
            flags.insert(0, "-a")

        cmd = ["wslpath"] + flags + [windows_path]
        try:
            res = subprocess.run(cmd, check=True, capture_output=True, text=True)
        except FileNotFoundError as e:
            raise RuntimeError("`wslpath` が見つかりません。WSL環境ですか?") from e
        except subprocess.CalledProcessError as e:
            raise RuntimeError(f"wslpath 実行失敗: {e.stderr.strip()}") from e

        out = res.stdout.strip()
        if not out:
            raise RuntimeError("wslpath の出力が空です。入力が不正な可能性があります。")
        return out
