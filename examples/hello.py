from forge import Forge

app = Forge()

@app.get("/")
def home(request):
    return "Hello, Forge!"

app.run()