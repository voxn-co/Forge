import socket

def run_server(app, host, port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind((host, port))
    server.listen(5)

    print(f"Forge running at http://{host}:{port}")

    while True:
        client, address = server.accept()

        request = client.recv(1024).decode("utf-8")

        if not request:
            client.close()
            continue

        request_line = request.splitlines()[0]
        method, path, _ = request_line.split()

        handler = app.router.resolve(method, path)

        if handler:
            body = handler(None)
            status = "200 OK"
        else:
            body = "404 Not Found"
            status = "404 NOT FOUND"

        response = (
            f"HTTP/1.1 {status}\r\n"
            "Content-Type: text/plain\r\n"
            f"Content-Length: {len(body.encode())}\r\n"
            "Connection: close\r\n"
            "\r\n"
            f"{body}"
        )

        client.sendall(response.encode())
        client.close()