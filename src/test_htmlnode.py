import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_prop_link(self):
        props = {
            "href": "https://www.google.com",
            "target": "_blank",
        }
        node = HTMLNode(tag = "a", props = props)
        self.assertEqual(node.props_to_html(), ' href="https://www.google.com" target="_blank"')

    def test_prop_img(self):
        props = {
            "height": "480",
            "width": "640",
            "alt": "alt text",
            "src": "some.png",
        }
        node = HTMLNode(tag = "a", props = props)
        self.assertEqual(node.props_to_html(), ' height="480" width="640" alt="alt text" src="some.png"')
        
    def test_no_props(self):
        node = HTMLNode()
        self.assertEqual(node.props_to_html(), "")

if __name__ == "__main__":
    unittest.main()
