from .route import Route


class Router:
    def __init__(self):
        self._routes = {}

    def add_route(self, method, path, handler):
        print(f"Registering: {method} {path}")
        route = Route(path, method, handler)
        self._routes[(method, path)] = route
        return route

    def resolve(self, method, path):
        route = self._routes.get((method, path))
        if route:
            return route, {}
        
        for route in self.all_routes():
            if route.method != method:
                continue

            params = self._match_path(route.path, path)

            if params is not None:
                return route, params
            
        return None, {}

    def all_routes(self):
        return self._routes.values()

    def route_count(self):
        return len(self._routes)
    
    def _match_path(self, route_path, request_path):
        route_parts = route_path.strip("/").split("/")
        request_parts = request_path.strip("/").split("/")

        if len(route_parts) != len(request_parts):
            return None
        
        params = {}

        for route_part, request_part in zip(route_parts, request_parts):
            if route_part.startswith("{") and route_part.endswith("}"):
                key = route_part[1: -1]
                params[key] = request_part
            elif route_part != request_part:
                return None
            
        return params