import unittest
from blocks import markdown_to_blocks

class TestBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self) -> None:
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
        md = ""
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, [])
        md = """

    # A tab and a heading


  Extra newline and whitespaces



 - one for the funny
- two for the LOLs

  - another list


"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "# A tab and a heading",
                "Extra newline and whitespaces",
                "- one for the funny\n- two for the LOLs",
                "- another list",
            ]
        )

if __name__ == "__main__":
    unittest.main()
