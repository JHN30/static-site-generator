import unittest
from block_markdown import markdown_to_blocks, block_to_block_type, BlockType, markdown_to_html_node

class TestBlockMarkdown(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
# This is a heading

This is a paragraph of text. It has some **bold** and _italic_ words inside of it.

- This is the first list item in a list block
- This is a list item
- This is another list item
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "# This is a heading",
                "This is a paragraph of text. It has some **bold** and _italic_ words inside of it.",
                "- This is the first list item in a list block\n- This is a list item\n- This is another list item",
            ],
        )

    def test_markdown_to_blocks_newlines(self):
        # Testing multiple empty lines between blocks
        md = """
This is block 1


This is block 2
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            ["This is block 1", "This is block 2"]
        )
    
    def test_block_to_block_types(self):
        # Heading
        self.assertEqual(block_to_block_type("# heading"), BlockType.HEADING)
        # Code
        self.assertEqual(block_to_block_type("```\ncode\n```"), BlockType.CODE)
        # Quote
        self.assertEqual(block_to_block_type("> quote\n> more quote"), BlockType.QUOTE)
        # Unordered List
        self.assertEqual(block_to_block_type("- item 1\n- item 2"), BlockType.UNORDERED_LIST)
        # Ordered List
        self.assertEqual(block_to_block_type("1. first\n2. second"), BlockType.ORDERED_LIST)
        # Paragraph
        self.assertEqual(block_to_block_type("just a normal paragraph"), BlockType.PARAGRAPH)

    def test_ordered_list_validation(self):
        # Starts with wrong number
        self.assertEqual(block_to_block_type("2. wrong"), BlockType.PARAGRAPH)
        # Skips a number
        self.assertEqual(block_to_block_type("1. first\n3. third"), BlockType.PARAGRAPH)
    
    def test_markdown_to_html_node(self):
        md = """
# Title

This is a paragraph with **bold**.

- Item 1
- Item 2
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Title</h1><p>This is a paragraph with <b>bold</b>.</p><ul><li>Item 1</li><li>Item 2</li></ul></div>"
        )