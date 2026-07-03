import typer

from forge.utils.config import load_config
from forge.utils.loader import load_app
from forge.utils.project import is_forge_project

app = typer.Typer()


@app.callback(invoke_without_command=True)
def dev():
    if not is_forge_project():
        typer.secho(
            "Not a Forge project.",
            fg=typer.colors.RED,
        )
        raise typer.Exit(1)

    config = load_config()

    forge = load_app()

    typer.secho("🔥 Starting Forge...", fg=typer.colors.CYAN)

    forge.run(
        host=config["host"],
        port=config["port"],
    )