import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FRONTEND = ROOT.parent / "frontend"


def load_config(path=None):
    with open(path or ROOT / "config.json", encoding="utf-8") as file:
        config = json.load(file)
    db = config.setdefault("db", {})
    overrides = {
        "host": os.getenv("DB_HOST"),
        "port": os.getenv("DB_PORT"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "name": os.getenv("DB_NAME"),
    }
    for key, value in overrides.items():
        if value is not None:
            db[key] = int(value) if key == "port" else value
    return config
