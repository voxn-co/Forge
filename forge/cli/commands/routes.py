import typer

from forge.utils.loader import load_app
from forge.utils.project import is_forge_project

app = typer.Typer()


@app.callback(invoke_without_command=True)
def routes():
    if not is_forge_project():
        typer.secho(
            "Not a Forge project.",
            fg=typer.colors.RED,
        )
        raise typer.Exit(1)

    forge = load_app()

    typer.echo("Method   Path         Handler")
    typer.echo("------   -----------  -------")

    for route in forge.router.all_routes():
        typer.echo(
            f"{route.method:<8} {route.path:<20} {route.handler.__name__}"
        )