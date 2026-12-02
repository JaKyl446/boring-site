#!/usr/bin/env python3
from textnode import TextType, TextNode

def main():
    node = TextNode("my anchor text", TextType.LINK, "https://www.boot.dev")
    print(node)

if __name__ == "__main__":
    main()
