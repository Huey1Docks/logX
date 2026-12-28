from src.task_class import Task, Task_Library
import json
from src.read_write import read, write


# create a task
def create_task(name: str, path: str):
    task = Task(name)

    data = read(path)
    if task.name in data:
        raise ValueError("{name} already exists in tasks")
    else:
        task_storage = Task_Library(name)
        task_storage.stats[task.date.isoformat()] = task.status
        ready_task = json.dumps(task_storage)

        ## TO_DO
        # data is a dict, rewrite {ready_task} addition
        # data += f",{ready_task}"

        write(path, data)
        return task


def update_json(path, task_node: Task):
    node = obj_to_dict(task_node)
    file = read(path)
    file[task_node.name] = node
    write(path, file)
    return


def obj_to_dict(node: Task) -> dict:
    node_dict = {}
    node_dict["name"] = node.name
    node_dict["date"] = node.date.isoformat()
    node_dict["status"] = node.status

    return node_dict
