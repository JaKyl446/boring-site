import re
from textnode import TextType, TextNode

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.PLAIN or old_node.text.count(delimiter) == 0:
            new_nodes.append(old_node)
            continue
        if old_node.text.count(delimiter) % 2 != 0:
            raise SyntaxError("Missing closing delimiter.")
        inline: bool = old_node.text[0:len(delimiter)] == delimiter
        splits = old_node.text.split(delimiter)
        for split in splits:
            if not split:
                continue
            if inline:
                new_nodes.append(TextNode(split, text_type))
            else:
                new_nodes.append(TextNode(split, TextType.PLAIN))
            inline = not inline
        return new_nodes

def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    matches = re.findall(r"!\[(.*?)\]\((.*?)\)", text)
    return matches

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    matches = re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)
    return matches


