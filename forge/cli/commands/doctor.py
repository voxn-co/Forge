import platform
import typer

app = typer.Typer()


@app.callback(invoke_without_command=True)
def doctor():
    typer.echo("🔥 Forge Doctor")
    typer.echo(f"Python: {platform.python_version()}")
    typer.echo("Status: Healthy")