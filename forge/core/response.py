from http import HTTPStatus


class Response:
    def __init__(
        self,
        body="",
        status=200,
        headers=None,
        content_type="text/plain; charset=utf-8",
    ):
        self.body = body
        self.status = status
        self.headers = headers or {}
        self.content_type = content_type

    def to_bytes(self):
        body = self.body.encode("utf-8")

        status = HTTPStatus(self.status)

        headers = {
            "Content-Type": self.content_type,
            "Content-Length": str(len(body)),
            "Connection": "close",
            **self.headers,
        }

        header_text = "".join(
            f"{k}: {v}\r\n"
            for k, v in headers.items()
        )

        return (
            f"HTTP/1.1 {self.status} {status.phrase}\r\n"
            f"{header_text}\r\n"
        ).encode() + body