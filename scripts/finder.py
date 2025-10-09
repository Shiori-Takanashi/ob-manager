from pathlib import Path
from config.settings import VAULT_ROOT


def find_target_dir(parm: list[str] | None, vault_dir: Path = VAULT_ROOT) -> Path:
    """
    parm: ["Python", "No02_Intermediate", "Generator"] のような階層指定リスト
    vault_dir: 省略時は VAULT_ROOT を基準とする
    """
    base = vault_dir or VAULT_ROOT

    if not parm:
        return vault_dir

    # list[str] を安全に結合して Path に変換
    target = base.joinpath(*parm).resolve()

    # 存在確認（任意）
    if not target.exists():
        raise FileNotFoundError(f"指定パスが存在しない: {target}")

    return target
