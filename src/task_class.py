from datetime import date


class Task:
    def __init__(self, name=None):
        self.name = name
        self.date = date.today()
        self.status = False


today = Task()
print(today.date.isoformat())
