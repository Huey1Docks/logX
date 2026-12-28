from datetime import date


class Task_Library:
    def __init__(self, name):
        self.task_name = name
        self.stats = {}

    def __repr__(self):
        return f"TASKS({self.task_name},{self.stats})"


class Task:
    def __init__(self, name=None, due_date=None, status=None):
        self.name = name
        self.due_date = due_date if due_date else date.today()
        self.status = status if status else "unchecked"

    def __repr__(self):
        return f"Task({self.name},{self.due_date.isoformat()},{self.status}"
