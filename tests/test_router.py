from forge.routing.router import Router


def test_add_route():
    router = Router()

    def home(request):
        return "Hello"

    route = router.add_route("GET", "/", home)

    assert route.path == "/"
    assert route.method == "GET"
    assert route.handler == home


def test_resolve_route():
    router = Router()

    def home(request):
        return "Hello"

    router.add_route("GET", "/", home)

    route = router.resolve("GET", "/")

    assert route is not None
    assert route.handler == home


def test_missing_route():
    router = Router()

    assert router.resolve("GET", "/missing") is None