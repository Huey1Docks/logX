import json
from pathlib import Path


def read(path):
    if path.exists:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data
    else:
        return {}


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file)
