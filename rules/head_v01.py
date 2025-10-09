import re
from config.mojis import EMOJIS, HW

paren_head01 = re.compile(r"^(#{1})\s(.*)$")
paren_head02 = re.compile(r"^(#{2})\s(.*)$")
paren_head03 = re.compile(r"^(#{3})\s(.*)$")
paren_head04 = re.compile(r"^(#{4})\s(.*)$")


line01 = "# 📢Python_Generator_Lesson_Part01"
line02 = "### 📝第01章：イテレータとイテラブルの概念"
line03 = "#### 1. `iter()` と `next()` の関係"
lines = [line01, line02, line03]


def fmt_heading_0927(line: str) -> str:
    paren_heads = [paren_head01, paren_head02, paren_head03, paren_head04]
    for index, paren_head in enumerate(paren_heads):
        m = re.match(paren_head, line)
        for emoji in EMOJIS.values():
            line = line.replace(emoji, "")
        if m:
            line = rf"{index + 1 * '#'}{HW}{EMOJIS[index + 1]}{HW}{m.group(2)}"
            return line
        else:
            continue


def get_head03(line: str) -> str | None:
    m = re.match(paren_head03, line)
    if m:
        return line
    else:
        line


def add_emoji_head03(line: str) -> str:
    m = re.match(paren_head03, line)
    if m:
        line = f"{m.group(1)}{HW}{EMOJIS[3]}{m.group(2)}"
        return line
    else:
        line


def get_head04(line: str) -> str:
    m = re.match(paren_head04, line)
    if m:
        return line
    else:
        line
