from .router import Router


class Forge:
    def __init__(self):
        self.router = Router()

    def route(self, path, methods=["GET"]):
        def decorator(func):
            for method in methods:
                self.router.add_route(method, path, func)
            return func
        return decorator

    def get(self, path):
        return self.route(path, ["GET"])

    def post(self, path):
        return self.route(path, ["POST"])

    def run(self, host="127.0.0.1", port=8000):
        from .server import run_server
        run_server(self, host, port)