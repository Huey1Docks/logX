from src.task_class import Task, Task_Library
from datetime import date
import json
from src.read_write import read, write


# create a task
def create_task(path, task_node: Task):
    node = obj_to_dict(task_node)
    file = read(path)
    file[task_node.name] = node
    write(path, file)
    return


def obj_to_dict(node: Task) -> dict:
    node_dict = {}
    node_dict["name"] = node.name
    node_dict["due_date"] = node.due_date.isoformat()
    node_dict["status"] = node.status

    return node_dict


def dict_to_obj(tasks):
    tl = []
    for key, value in tasks.items():
        due_date = date.fromisoformat(value["due_date"])
        node = Task(key, due_date, value["status"])
    return
