import unittest
from split_nodes import split_nodes_delimiter
from textnode import TextType, TextNode

class TestSplitNodes(unittest.TestCase):
    def test_split_code(self) -> None:
        node = TextNode("This is text with a `code block` word", TextType.PLAIN)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        expected = [
            TextNode("This is text with a ", TextType.PLAIN),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.PLAIN),
        ]
        self.assertEqual(new_nodes, expected)

    def test_split_bold(self) -> None:
        node = TextNode("This is text with a **bold** word", TextType.PLAIN)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [
            TextNode("This is text with a ", TextType.PLAIN),
            TextNode("bold", TextType.BOLD),
            TextNode(" word", TextType.PLAIN),
        ]
        self.assertEqual(new_nodes, expected)
        
    def test_split_first_word_italic(self) -> None:
        node = TextNode("_This_ is text with a italic word", TextType.PLAIN)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        expected = [
            TextNode("This", TextType.ITALIC),
            TextNode(" is text with a italic word", TextType.PLAIN),
        ]
        self.assertEqual(new_nodes, expected)
        
    def test_split_multiple_times(self) -> None:
        node = TextNode("Test **bold** _italic_", TextType.PLAIN)
        nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        new_nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
        expected = [
            TextNode("Test ", TextType.PLAIN),
            TextNode("bold", TextType.BOLD),
            TextNode(" ", TextType.PLAIN),
            TextNode("italic", TextType.ITALIC),
        ]
        self.assertEqual(new_nodes, expected)

    def test_split_no_closing_delimiter(self) -> None:
        node = TextNode("Test `code block without closing it", TextType.PLAIN)
        expected = "Missing closing delimiter."
        try:
            new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        except Exception as e:
            result = e
        assert isinstance(result, SyntaxError)
        assert str(result) == expected
        # self.assertRaises(SyntaxError, msg="Missing closing delimiter.")
        
if __name__ == "__main__":
    unittest.main()
