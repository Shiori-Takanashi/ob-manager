from pathlib import Path


def find_project_root(start: Path | None) -> Path | None:
    """
    プロジェクトルートディレクトリを探索して返す関数。

    `patterns` に含まれるディレクトリ名（例: `.git`, `.venv`, `venv`, `.env`, `env`）
    を探索の手掛かりとして、指定されたパスから親ディレクトリへ順に遡る。
    最初に一致するパターンを含むディレクトリが見つかった場合、
    その親ディレクトリを「プロジェクトルート」として返す。

    引数 `start` はファイルまたはディレクトリのいずれも指定可能である。
    - ファイルが渡された場合、その親ディレクトリを探索の起点とする。
    - ディレクトリが渡された場合、そのディレクトリ自身を起点とする。
    - None が渡された場合、`__file__` が基準として用いられる。

    Args:
        start (Path | None): 探索の起点となるパス。
            - ファイルまたはディレクトリを指定可能。
            - None の場合は、呼び出し元モジュールの `__file__` を起点とする。

    Returns:
        Path | None: 発見されたプロジェクトルートの絶対パス。
            - 該当するディレクトリが見つかった場合、そのディレクトリを返す。
            - 見つからなかった場合は None を返す。

    Note:
        - 戻り値は `.resolve()` により絶対パスに正規化される。
        - 複数の探索パターンが存在する場合、最も探索起点に近いものが優先される。
    """
    topdirs = [".git", ".venv", "venv", ".env", "env"]

    if start is None:
        start = Path(__file__)

    if start.is_file():
        start = start.parent

    start = start.resolve()

    for topdir in topdirs:
        for directory in [start] + list(start.parents):
            if (directory / topdir).is_dir():
                return directory
    return None
