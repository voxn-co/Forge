from forge import Forge

app = Forge()


def home(request):
    return f"""
Method: {request.method}
Path: {request.path}
User-Agent: {request.headers.get('User-Agent')}
"""


app.at("/").get(home)

app.run()