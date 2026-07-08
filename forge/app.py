from .routing.router import Router
from .routing.builder import RouteBuilder


class Forge:
    def __init__(self):
        self.router = Router()

    def add_route(self, method, path, handler):
        return self.router.add_route(method, path, handler)

    # Default GET
    def at(self, path):
        return RouteBuilder(self, path, "GET")

    def get(self, path):
        return RouteBuilder(self, path, "GET")

    def post(self, path):
        return RouteBuilder(self, path, "POST")

    def put(self, path):
        return RouteBuilder(self, path, "PUT")

    def patch(self, path):
        return RouteBuilder(self, path, "PATCH")

    def delete(self, path):
        return RouteBuilder(self, path, "DELETE")

    def run(self, host="127.0.0.1", port=8000):
        from .core.server import run_server
        run_server(self, host, port)