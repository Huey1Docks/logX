from src.task_class import Task
from datetime import date
from src.read_write import read, write


# create a task
def create_task(path, name, due_date=None, start_date=None):

    instances = read(path)
    if any(task.name == name for task in instances):
        raise ValueError("task name already exists")
    node = Task(name, due_date=due_date, start_date=start_date)
    write(path)
    return node
