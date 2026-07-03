import importlib.util
from pathlib import Path


def load_app():
    app_path = Path("app.py")

    spec = importlib.util.spec_from_file_location(
        "forge_user_app",
        app_path,
    )

    module = importlib.util.module_from_spec(spec)

    spec.loader.exec_module(module)

    return module.app