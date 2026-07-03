from forge.responses import Text


def test_text_response():
    response = Text("Hello")

    data = response.to_bytes()

    assert b"HTTP/1.1 200 OK" in data
    assert b"Hello" in data