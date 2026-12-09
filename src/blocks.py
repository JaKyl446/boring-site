import re
from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown: str) -> list[str]:
    if not markdown:
        return []
    input: list[str] = markdown.split("\n\n")
    output: list[str] = []
    for block in input:
        block = block.strip()
        if not block:
            continue
        output.append(block)
    return output

def block_to_block_type(block: str) -> BlockType:
    match block:
        case b if re.findall(r"^#{1,6}[ ]{1}\w+", b):
            return BlockType.HEADING
        case b if re.findall(r"^`{3}\n[\w\W]*`{3}$", b):
            return BlockType.CODE
        case b if re.findall(r">[ ]?\w+.*", b):
            return BlockType.QUOTE
        case b if re.findall(r"-[ ]\w+.*", b):
            return BlockType.UNORDERED_LIST
        case b if re.findall(r"\d+[.][ ].+", b):
            lines = b.split("\n")
            for i in range(len(lines)):
                if i+1 != int(lines[i].split(".")[0]):
                    return BlockType.PARAGRAPH
            return BlockType.ORDERED_LIST
        case _:
            return BlockType.PARAGRAPH
