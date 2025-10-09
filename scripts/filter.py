from pathlib import Path
from typing import Sequence
import re


def filter_mdpath(
    path: Path,
    terms: str | Sequence[str],
    *,
    include: bool = True,
    use_regex: bool = False,
) -> bool:
    """単一のPathに対するフィルタ判定。条件を満たすならTrue"""
    if isinstance(terms, str):
        terms = [terms]

    name = path.name

    if use_regex:
        matched = any(re.search(p, name) for p in terms)
    else:
        matched = any(t in name for t in terms)

    return (include and matched) or (not include and not matched)


def filter_mdpaths(
    targets: Sequence[Path],
    terms: str | Sequence[str],
    *,
    include: bool = True,
    use_regex: bool = False,
) -> list[Path]:
    """複数のPathを対象にfilter_mdpath()を適用"""
    return [
        path
        for path in targets
        if filter_mdpath(path, terms, include=include, use_regex=use_regex)
    ]
