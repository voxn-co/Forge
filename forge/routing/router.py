from .route import Route


class Router:
    def __init__(self):
        self.routes = {}

    def add_route(self, method, path, handler):
        route = Route(path, method, handler)
        self.routes[(method, path)] = route
        return route

    def resolve(self, method, path):
        return self.routes.get((method, path))