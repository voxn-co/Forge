import platform
import typer

from forge import __version__

app = typer.Typer()


@app.callback(invoke_without_command=True)
def version():
    typer.echo(f"Forge {__version__}")
    typer.echo(f"Python {platform.python_version()}")
    typer.echo(f"Platform {platform.system()}")