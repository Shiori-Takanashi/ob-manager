from config.paths import ABS_OUT_FILE
import re
from pathlib import Path

# 見出しレベルごとの絵文字を定義
EMOJIS = {
    1: "📢",
    2: "📍",
    3: "📝",
}

paren_heading = re.compile(r"^(#{1,3})\s*(.*)$")
paren_fw_paren = re.compile(r"（.*?）")
paren_emoji = re.compile(r"^[📢📍📝]\s*")

with open(ABS_OUT_FILE, "r", encoding="utf8") as f:
    mdpath = Path(f.readline().strip())


lines = []
with open(mdpath, "r", encoding="utf8") as f:
    for line in f:
        line = line.rstrip("\n")
        m = paren_heading.match(line)

        if m:
            hashes, content = m.groups()
            level = len(hashes)

            # 全角カッコ除去
            content = paren_fw_paren.sub("", content)
            # 先頭の既存絵文字を除去
            content = paren_emoji.sub("", content).strip()

            # 統一絵文字を付与
            emoji = EMOJIS.get(level, "")
            if emoji:
                line = f"{hashes} {emoji} {content}"
            else:
                line = f"{hashes} {content}"

        lines.append(line)

mdpath.write_text("\n".join(lines) + "\n", encoding="utf8")
