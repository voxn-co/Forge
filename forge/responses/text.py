from forge.core.response import Response


class Text(Response):
    def __init__(self, text, status=200):
        super().__init__(
            body=text,
            status=status,
            content_type="text/plain; charset=utf-8",
        )