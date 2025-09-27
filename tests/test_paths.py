from pathlib import Path
from config.paths import ROOT, OUT, ABS_OUT_FILE, REL_OUT_FILE, find_project_root

correct_root = Path(__file__).resolve().parent.parent


def test_find_root_from_various_starts(tmp_path):
    starts: list[Path] = [
        Path(__file__),
        None,
        ROOT,
        OUT,
        ABS_OUT_FILE,
        REL_OUT_FILE,
    ]

    roots = [find_project_root(start) for start in starts]

    for root in roots:
        assert root == correct_root
