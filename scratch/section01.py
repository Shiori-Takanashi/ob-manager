from scripts.load_content import generate_line_from_mdpath
from config.paths import EXP_MD_FILE
from src.line_rules.heading import get_head03, add_emoji_head03
from config.paths import OUT
from scripts.write_file import write_file

gen_line = generate_line_from_mdpath(EXP_MD_FILE)

lines = []
for line in gen_line:
    line = get_head03(line)
    if line:
        lines.append(line)

text = []
for line in lines:
    line = add_emoji_head03(line)
    if line:
        text.append(line)


OUT.mkdir(exist_ok=True)
out_file = OUT / "sections.md"

write_file(text, out_file)
