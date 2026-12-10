from split_nodes import split_nodes_delimiter, split_nodes_image, split_nodes_link
from textnode import TextNode, TextType, text_node_to_html_node
from htmlnode import HTMLNode
from parentnode import ParentNode
from leafnode import LeafNode
from blocks import BlockType, markdown_to_blocks, block_to_block_type

def text_to_textnodes(text: str) -> list[TextNode]:
    nodes: list[TextNode] = [TextNode(text, TextType.PLAIN)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes

def markdown_to_html_node(markdown: str) -> ParentNode:
    md_splits: list[str] = markdown_to_blocks(markdown)
    block_nodes: list[HTMLNodes] = []
    for md in md_splits:
        bt = block_to_block_type(md)
        match bt:
            case BlockType.PARAGRAPH:
                block_nodes.append(paragraph_helper(md))
            case BlockType.HEADING:
                block_nodes.append(heading_helper(md))
            case BlockType.CODE:
                block_nodes.append(code_helper(md))
            case BlockType.QUOTE:
                block_nodes.append(quote_helper(md))
            case BlockType.UNORDERED_LIST:
                block_nodes.append(unordered_list_helper(md))
            case BlockType.ORDERED_LIST:
                block_nodes.append(ordered_list_helper(md))
            case _:
                raise NotImplementedError
    return ParentNode("div", block_nodes)

def paragraph_helper(text: str) -> ParentNode:
    return ParentNode("p", text_to_children(text.replace("\n", " ")))

def heading_helper(text: str) -> ParentNode:
    h = 1
    for i in range(1, 7):
        match text[i]:
            case " ":
                break
            case "#":
                h += 1
    return ParentNode(f"h{h}", text_to_children(text[h+1:]))

def code_helper(text: str) -> ParentNode:
    code = LeafNode("code", text[4:-3])
    return ParentNode("pre", [code])

def quote_helper(text: str) -> ParentNode:
    quote = ParentNode("p", text_to_children(text[1:].replace("\n> ", " ").replace("\n>", " ").strip()))
    return ParentNode("blockquote", [quote])

def unordered_list_helper(text: str) -> ParentNode:
    items: list[LeafNode] = []
    splits = text.split("\n")
    for s in splits:
        items.append(LeafNode("li", s[2:]))
    return ParentNode("ul", items)

def ordered_list_helper(text: str) -> ParentNode:
    items: list[LeafNode] = []
    splits = text.split("\n")
    i = 0
    for s in splits:
        i += 1
        idx = len(str(i)) + 2
        items.append(LeafNode("li", s[idx:]))
    return ParentNode("ol", items)

def text_to_children(text: str) -> list[LeafNode]:
    text_nodes: list[TextNode] = text_to_textnodes(text)
    leaf_nodes: list[LeafNode] = []
    for tn in text_nodes:
        leaf_nodes.append(text_node_to_html_node(tn))
    return leaf_nodes


