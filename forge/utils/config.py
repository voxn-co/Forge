from pathlib import Path
import tomllib


def load_config():
    config_path = Path("forge.toml")

    if not config_path.exists():
        raise FileNotFoundError("forge.toml not found.")

    with open(config_path, "rb") as f:
        return tomllib.load(f)