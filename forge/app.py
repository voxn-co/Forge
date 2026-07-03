from .router import Router

class Forge:
    def __init__(self):
        self.router = Router()

    def get(self, path):
        def decorator(func):
            self.router.add_router("GET", path, func)
            return func
        return decorator

    def post(self, path):
        def decorator(func):
            self.router.add_route("POST", path, func)
            return func
        return decorator
    
    def run(self, host="127.0.0.1", port=8000):
        from .server import run_server
        run_server(self, host, port)