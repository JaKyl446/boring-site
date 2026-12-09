import unittest
from blocks import BlockType, block_to_block_type, markdown_to_blocks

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

    def test_block_to_block_type_paragraph(self) -> None:
        bt = block_to_block_type("normal paragraph")
        self.assertEqual(bt, BlockType.PARAGRAPH)

    def test_block_to_block_type_heading(self) -> None:
        bt = block_to_block_type("# Heading 1")
        self.assertEqual(bt, BlockType.HEADING)
        bt = block_to_block_type("###### Heading 6")
        self.assertEqual(bt, BlockType.HEADING)
        bt = block_to_block_type("####### Heading 7? Nope!")
        self.assertEqual(bt, BlockType.PARAGRAPH)

    def test_block_to_block_type_code(self) -> None:
        bt = block_to_block_type("```\ncode\nmore code\n```")
        self.assertEqual(bt, BlockType.CODE)

    def test_block_to_block_type_quote(self) -> None:
        bt = block_to_block_type("> Don't quote me\n>on that")
        self.assertEqual(bt, BlockType.QUOTE)

    def test_block_to_block_type_unordered_list(self) -> None:
        bt = block_to_block_type("- item1\n- item 2\n- another item")
        self.assertEqual(bt, BlockType.UNORDERED_LIST)

    def test_block_to_block_type_ordered_list(self) -> None:
        bt = block_to_block_type("1. first item\n2. second item\n3. third item")
        self.assertEqual(bt, BlockType.ORDERED_LIST)
        bt = block_to_block_type("0. first item\n2. second item\n3. third item")
        self.assertEqual(bt, BlockType.PARAGRAPH)
        bt = block_to_block_type("1. first item\n2. second item\n4. third item")
        self.assertEqual(bt, BlockType.PARAGRAPH)

if __name__ == "__main__":
    unittest.main()
