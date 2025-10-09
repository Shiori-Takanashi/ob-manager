from pathlib import Path
import re


def _rename_prefix(
    target: Path,
    old_pattern: str,
    new_prefix: str,
    *,
    is_dir: bool,
    use_regex: bool = True,
) -> Path:
    """
    共通内部関数。ファイル・ディレクトリの種別を指定。
    old_pattern が正規表現の場合は use_regex=True とする。
    """
    if not target.exists():
        raise FileNotFoundError(f"対象が存在しない: {target}")
    if is_dir and not target.is_dir():
        raise NotADirectoryError(f"ディレクトリではない: {target}")
    if not is_dir and not target.is_file():
        raise IsADirectoryError(f"ファイルではない: {target}")

    name = target.name

    if use_regex:
        # old_pattern を正規表現として解釈
        if not re.search(old_pattern, name):
            return target.resolve()
        new_name = re.sub(old_pattern, new_prefix, name, count=1)
    else:
        # リテラル一致として扱う
        if not name.startswith(old_pattern):
            return target.resolve()
        new_name = name.replace(old_pattern, new_prefix, 1)

    new_path = target.parent / new_name
    target.rename(new_path)
    return new_path.resolve()


def rename_dir_prefix(
    target_dir: Path, old_pattern: str, new_prefix: str, *, use_regex: bool = True
) -> Path:
    """ディレクトリ名の接頭辞を正規表現またはリテラルで置換"""
    return _rename_prefix(
        target_dir, old_pattern, new_prefix, is_dir=True, use_regex=use_regex
    )


def rename_file_prefix(
    target_file: Path, old_pattern: str, new_prefix: str, *, use_regex: bool = True
) -> Path:
    """ファイル名の接頭辞を正規表現またはリテラルで置換"""
    return _rename_prefix(
        target_file, old_pattern, new_prefix, is_dir=False, use_regex=use_regex
    )


def rename_dirs_prefix(
    target_dirs: list[Path],
    old_pattern: str,
    new_prefix: str,
    *,
    use_regex: bool = True,
) -> list[Path]:
    """複数のディレクトリ名の接頭辞を正規表現またはリテラルで置換"""
    results = []
    for target_dir in target_dirs:
        result = _rename_prefix(
            target_dir, old_pattern, new_prefix, is_dir=True, use_regex=use_regex
        )
        results.append(result)
    return results


def rename_files_prefix(
    target_files: list[Path],
    old_pattern: str,
    new_prefix: str,
    *,
    use_regex: bool = True,
) -> list[Path]:
    """複数のファイル名の接頭辞を正規表現またはリテラルで置換"""
    results = []
    for target_file in target_files:
        result = _rename_prefix(
            target_file, old_pattern, new_prefix, is_dir=False, use_regex=use_regex
        )
        results.append(result)
    return results
