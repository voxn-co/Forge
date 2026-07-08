from urllib.parse import urlparse, parse_qs


class Request:
    def __init__(self, raw_request: str):
        self.raw = raw_request

        request_line = raw_request.splitlines()[0]
        self.method, target, self.version = request_line.split()

        parsed = urlparse(target)

        self.path = parsed.path
        self.query = {
            key: values[0] if len(values) == 1 else values
            for key, values in parse_qs(parsed.query).items()
        }

        self.headers = {}

        lines = raw_request.split("\r\n")

        for line in lines[1:]:
            if line == "":
                break

            if ":" in line:
                key, value = line.split(":", 1)
                self.headers[key.strip()] = value.strip()

        self.body = ""

        self.params = {}