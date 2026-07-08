class RouteBuilder:
    def __init__(self, app, path, method):
        self.app = app
        self.path = path
        self.method = method

    def __call__(self, handler):
        route = self.app.add_route(
            method=self.method,
            path=self.path,
            handler=handler,
        )

        self.route = route
        return handler

    def name(self, name):
        self.route.name = name
        return self