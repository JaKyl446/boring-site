import re
from textnode import TextType, TextNode

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    if not old_nodes:
        return new_nodes
    for old_node in old_nodes:
        if old_node.text_type != TextType.PLAIN or old_node.text.count(delimiter) == 0:
            new_nodes.append(old_node)
            continue
        if old_node.text.count(delimiter) % 2 != 0:
            raise SyntaxError("Missing closing delimiter.")
        inline = False
        splits = old_node.text.split(delimiter)
        for split in splits:
            if not split:
                inline = not inline
                continue
            if inline:
                new_nodes.append(TextNode(split, text_type))
            else:
                new_nodes.append(TextNode(split, TextType.PLAIN))
            inline = not inline
    return new_nodes

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNodes]:
    new_nodes: list[TextNode] = []
    if not old_nodes:
        return new_nodes
    for old_node in old_nodes:
        if old_node.text_type != TextType.PLAIN:
            new_nodes.append(old_node)
            continue
        matches: list[tuple[str, str]] = extract_markdown_images(old_node.text)
        text = old_node.text
        for match in matches:
            splits = text.split(f"![{match[0]}]({match[1]})", maxsplit=1)
            if splits[0]:
                new_nodes.append(TextNode(splits[0], TextType.PLAIN))
            new_nodes.append(TextNode(match[0], TextType.IMAGE, match[1]))
            if len(splits) == 2:
                text = splits[1]
        if text:
            new_nodes.append(TextNode(text, TextType.PLAIN))
    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    if not old_nodes:
        return new_nodes
    for old_node in old_nodes:
        if old_node.text_type != TextType.PLAIN:
            new_nodes.append(old_node)
            continue
        matches: list[tuple[str, str]] = extract_markdown_links(old_node.text)
        text = old_node.text
        for match in matches:
            splits = text.split(f"[{match[0]}]({match[1]})", maxsplit=1)
            if splits[0]:
                new_nodes.append(TextNode(splits[0], TextType.PLAIN))
            new_nodes.append(TextNode(match[0], TextType.LINK, match[1]))
            if len(splits) == 2:
                text = splits[1]
        if text:
            new_nodes.append(TextNode(text, TextType.PLAIN))
    return new_nodes
                

def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    matches = re.findall(r"!\[(.*?)\]\((.*?)\)", text)
    return matches

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    matches = re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)
    return matches

