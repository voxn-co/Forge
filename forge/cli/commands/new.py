from pathlib import Path
from importlib import resources
import typer

app = typer.Typer()


def render_template(template_name: str, **context) -> str:
    template = (
        resources.files("forge.cli.templates")
        .joinpath(template_name)
        .read_text(encoding="utf-8")
    )

    for key, value in context.items():
        template = template.replace(f"{{{{ {key} }}}}", str(value))

    return template


@app.callback(invoke_without_command=True)
def new(name: str):
    project = Path(name)

    if project.exists():
        typer.secho(f"Project '{name}' already exists.", fg=typer.colors.RED)
        raise typer.Exit(1)

    typer.secho("🔥 Creating Forge project...", fg=typer.colors.CYAN)

    project.mkdir()

    for folder in (
        "routes",
        "templates",
        "static",
        "tests",
        "app",
    ):
        (project / folder).mkdir()

    files = {
        "app.py": "app.py.tpl",
        "forge.toml": "forge.toml.tpl",
        "README.md": "readme.md.tpl",
        ".gitignore": "gitignore.tpl",
        "requirements.txt": "requirements.txt.tpl",
    }

    for filename, template in files.items():
        content = render_template(
            template,
            project_name=name,
        )

        (project / filename).write_text(
            content,
            encoding="utf-8",
        )

        typer.echo(f"✓ {filename}")

    typer.secho("\nProject created successfully!", fg=typer.colors.GREEN)

    typer.echo(f"\nNext steps:")
    typer.echo(f"  cd {name}")
    typer.echo("  forge dev")