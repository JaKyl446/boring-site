import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq_type(self):
        node = TextNode("text", TextType.ITALIC)
        node2 = TextNode("text", TextType.PLAIN)
        self.assertNotEqual(node, node2)

    def test_not_eq_text(self):
        node = TextNode("foo", TextType.BOLD)
        node2 = TextNode("bar", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_not_eq_link(self):
        node = TextNode("booty", TextType.LINK, "https://boot.dev")
        node2 = TextNode("booty", TextType.IMAGE, "https://boot.dev")
        self.assertNotEqual(node, node2)

    def test_eq_link(self):
        node = TextNode("booty", TextType.LINK, "https://boot.dev")
        node2 = TextNode("booty", TextType.LINK, "https://boot.dev")
        self.assertEqual(node, node2)

    def test_plain(self):
        node = TextNode("This is a text node", TextType.PLAIN)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("This is a text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a text node")

    def test_italic(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is a text node")

    def test_code(self):
        node = TextNode("This is a text node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a text node")

    def test_link(self):
        node = TextNode("This is a text node", TextType.LINK, "https://www.boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a text node")
        self.assertEqual(html_node.props["href"], "https://www.boot.dev")

    def test_image(self):
        node = TextNode("This is a JPEG XL", TextType.IMAGE, "./image.jxl")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props["src"], "./image.jxl")
        self.assertEqual(html_node.props["alt"], "This is a JPEG XL")


if __name__ == "__main__":
    unittest.main()
