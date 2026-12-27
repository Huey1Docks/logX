import json
from pathlib import Path


PATH = Path("./stats.json")


def read():
    if PATH.exists():
        with open(PATH, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data
    else:
        return {}


def write(data):
    with open(PATH, "w", encoding="utf-8") as file:
        json.dump(data, file)
