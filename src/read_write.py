import json
from src.task_class import Task
from pathlib import Path


def read(path):
    if not path.exists():
        return []

    with open(path, "r", encoding="utf-8") as file:
        date = json.load(file)

    Task.instances.clear()
    Task.load_all(date)
    return Task.instances


def write(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(Task.all_to_dicts(), file, indent=2)
