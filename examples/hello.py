from forge import Forge

app = Forge()


def home(request):
    return "Hello, Forge!"


app.at("/").get(home)

app.run()