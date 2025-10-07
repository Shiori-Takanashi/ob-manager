from config.paths import EXP_MD_FILE
from scripts.load_content import generate_line_from_mdpath


def test_generate_line_from_mdpath():
    gen_line = generate_line_from_mdpath(EXP_MD_FILE)

    for i in range(0, 10):
        line = next(gen_line)
        assert isinstance(line, str)
