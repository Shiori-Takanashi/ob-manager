from pathlib import Path


def search_dirs_in_target(target_dir: Path) -> list[Path]:
    """
    指定ディレクトリ直下のサブディレクトリ一覧を返す。
    絶対パス（resolve() 済み Path オブジェクト）で返却する。
    """
    if not isinstance(target_dir, Path):
        print(type(target_dir))
        raise TypeError(f"Pathクラスではない： {target_dir}")
    if not target_dir.exists():
        raise FileNotFoundError(f"指定ディレクトリが存在しない: {target_dir}")
    if not target_dir.is_dir():
        raise NotADirectoryError(f"ディレクトリではない: {target_dir}")

    result: list[Path] = []
    for path in target_dir.iterdir():
        if path.is_dir():
            result.append(path.resolve())

    return result


def search_mdfiles_in_target(target_dir: Path) -> list[Path]:
    """
    指定ディレクトリ配下の md ファイルのうち、空でないものを返す。
    絶対パス（resolve() 済み Path オブジェクト）で返却する。
    """
    if not target_dir.exists():
        raise FileNotFoundError(f"指定ディレクトリが存在しない: {target_dir}")
    if not target_dir.is_dir():
        raise NotADirectoryError(f"ディレクトリではない: {target_dir}")

    result: list[Path] = []
    for path in target_dir.glob("*.md"):
        # サイズが0のファイルを除外
        if path.stat().st_size > 0:
            result.append(path.resolve())

    return result
