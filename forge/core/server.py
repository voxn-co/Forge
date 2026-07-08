import socket
from .request import Request
from ..responses import Text

def run_server(app, host, port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind((host, port))
    server.listen(5)

    print(f"Forge running at http://{host}:{port}")

    while True:
        client, address = server.accept()

        raw_request = client.recv(8192).decode("utf-8")

        if not raw_request:
            client.close()
            continue

        

        request = Request(raw_request)

        route, params = app.router.resolve(request.method, request.path)

        request.params = params

        if route:
            result = route.handler(request)

            if isinstance(result, str):
                result = Text(result)

            response = result
        else:
            response = Text("404 Not Found", status=404)

        client.sendall(response.to_bytes())
        client.close()