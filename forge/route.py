class RouteBuilder:
    def __init__(self, app, path):
        self.app = app
        self.path = path

    def get(self, handler):
        self.app.router.add_route("GET", self.path, handler)
        return self

    def post(self, handler):
        self.app.router.add_route("POST", self.path, handler)
        return self

    def put(self, handler):
        self.app.router.add_route("PUT", self.path, handler)
        return self

    def delete(self, handler):
        self.app.router.add_route("DELETE", self.path, handler)
        return self