from datetime import date


class Task_Library:
    def __init__(self, name):
        self.task_name = name
        self.stats = {}

    def __repr__(self):
        return f"TASKS({self.task_name},{self.stats})"


class Task:
    def __init__(self, name=None):
        self.name = name
        self.date = date.today()
        self.status = "unchecked"

    def __repr__(self):
        return f"Task({self.name},{self.date.isoformat()},{self.status}"
