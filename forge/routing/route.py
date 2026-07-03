class Route:
    def __init__(self, path, method, handler):
        self.path = path
        self.method = method
        self.handler = handler

        self.name = None
        self.middleware = []
        self.cache = None