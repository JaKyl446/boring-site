import unittest
from textnode import TextNode, TextType
from text_to_nodes import text_to_textnodes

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

if __name__ == "__main__":
    unittest.main()

