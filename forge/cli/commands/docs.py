import typer

app = typer.Typer()


@app.callback(invoke_without_command=True)
def docs():
    typer.echo("📚 Documentation generator coming soon.")