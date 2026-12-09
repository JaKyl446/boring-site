def markdown_to_blocks(markdown: str) -> list[str]:
    if not markdown:
        return []
    input: list[str] = markdown.split("\n\n")
    output: list[str] = []
    for block in input:
        block = block.strip()
        if not block:
            continue
        output.append(block)
    return output
    
