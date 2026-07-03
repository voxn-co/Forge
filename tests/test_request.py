from forge.core.request import Request


def test_request_method():
    raw = (
        "GET / HTTP/1.1\r\n"
        "Host: localhost\r\n"
        "\r\n"
    )

    request = Request(raw)

    assert request.method == "GET"
    assert request.path == "/"


def test_query_parameters():
    raw = (
        "GET /users?page=2&limit=10 HTTP/1.1\r\n"
        "Host: localhost\r\n"
        "\r\n"
    )

    request = Request(raw)

    assert request.query["page"] == "2"
    assert request.query["limit"] == "10"