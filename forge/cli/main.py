import typer

from forge.cli.commands.dev import app as dev_app
from forge.cli.commands.doctor import app as doctor_app
from forge.cli.commands.docs import app as docs_app
from forge.cli.commands.new import app as new_app
from forge.cli.commands.test import app as test_app
from forge.cli.commands.version import app as version_app
from forge.cli.commands.routes import app as routes_app

app = typer.Typer(
    help="Forge CLI"
)

app.add_typer(
    dev_app,
    name="dev",
)

app.add_typer(
    doctor_app,
    name="doctor",
)

app.add_typer(
    docs_app,
    name="docs",
)

app.add_typer(
    new_app,
    name="new",
)

app.add_typer(
    test_app,
    name="test",
)

app.add_typer(
    version_app,
    name="version",
)

app.add_typer(
    routes_app,
    name="routes",
)

if __name__ == "__main__":
    app()