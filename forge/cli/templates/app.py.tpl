from forge import Forge
from forge.responses import Text

app = Forge()

@app.at("/")
def home(request):
    return Text("🔥 Welcome to {{ project_name }}!")