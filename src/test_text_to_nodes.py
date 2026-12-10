import unittest
from textnode import TextNode, TextType
from text_to_nodes import text_to_textnodes, markdown_to_html_node

class TestTextToNodes(unittest.TestCase):
    def test_text_to_textnodes(self) -> None:
        nodes = text_to_textnodes("")
        expected = []
        self.assertListEqual(nodes, expected)
        s = "**bold**_italic_`code``code`_italic_**bold**"
        nodes = text_to_textnodes(s)
        expected = [
            TextNode("bold", TextType.BOLD),
            TextNode("italic", TextType.ITALIC),
            TextNode("code", TextType.CODE),
            TextNode("code", TextType.CODE),
            TextNode("italic", TextType.ITALIC),
            TextNode("bold", TextType.BOLD),
        ]
        self.assertListEqual(nodes, expected)
        nodes = text_to_textnodes(
            "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        )
        expected = [
            TextNode("This is ", TextType.PLAIN),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.PLAIN),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.PLAIN),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.PLAIN),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.PLAIN),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        self.assertListEqual(nodes, expected)

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_heading(self):
        md = """
# heading1

## heading2

###### heading6

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>heading1</h1><h2>heading2</h2><h6>heading6</h6></div>",
        )


    def test_codeblock(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_quote(self):
        md = """
> Don't quote me
>on that.
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote><p>Don't quote me on that.</p></blockquote></div>",
        )

    def test_unordered_list(self):
        md = """
- item1
- item two
- yet another item

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>item1</li><li>item two</li><li>yet another item</li></ul></div>",
        )

    def test_ordered_list(self):
        md = """
1. item1
2. item two
3. yet another item

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>item1</li><li>item two</li><li>yet another item</li></ol></div>",
        )

if __name__ == "__main__":
    unittest.main()

