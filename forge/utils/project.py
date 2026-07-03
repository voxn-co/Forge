from pathlib import Path


def is_forge_project():
    return Path("forge.toml").exists() and Path("app.py").exists()