from forge.core.response import Response


class HTML(Response):
    def __init__(self, html, status=200):
        super().__init__(
            body=html,
            status=status,
            content_type="text/html; charset=utf-8",
        )