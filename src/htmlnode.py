class HTMLNode():
    def __init__(self, tag: str = None, value: str = None,
                 children: list[HTMLNode] = None, props: dict[str, str] = None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self) -> str:
        raise NotImplementedError

    def props_to_html(self) -> str:
        result: str = ""
        if not self.props:
            return result
        for prop in self.props:
            result += f' {prop}="{self.props[prop]}"'
        return result

    def __repr__(self) -> str:
        return f"tag={self.tag}, value={self.value}, children={self.children}, props={self.props}"
