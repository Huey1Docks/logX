from task_class import Task, Task_Library
import json
from read_write import read, write, PATH


# create a task
def create_task(name: str):
    task = Task(name)

    data = read()
    if task.name in data:
        raise ValueError("{name} already exists in tasks")
    else:
        task_storage = Task_Library(name)
        task_storage.stats[task.date.isoformat()] = task.status
        ready_task = json.dumps(task_storage)

        data.append(ready_task)
        write(data)
        return task
