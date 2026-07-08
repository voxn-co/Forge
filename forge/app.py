from .routing.router import Router
from .routing.builder import RouteBuilder


class Forge:
    def __init__(self):
        self.router = Router()

    def at(self, path):
        return RouteBuilder(self, path)

    def run(self, host="127.0.0.1", port=8000):
        from .core.server import run_server
        run_server(self, host, port)

    def add_route(self, method, path, handler):
        return self.router.add_route(method, path, handler)