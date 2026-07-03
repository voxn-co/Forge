import json

from forge.core.response import Response


class JSON(Response):
    def __init__(self, data, status=200):
        super().__init__(
            body=json.dumps(data),
            status=status,
            content_type="application/json",
        )