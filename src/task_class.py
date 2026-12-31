from datetime import date
import uuid


class Task:
    instances = []

    @classmethod
    def all_to_dicts(cls):
        return {t.id: t.obj_to_dict() for t in cls.instances}

    @classmethod
    def load_all(cls, data):
        for d in data.values():
            cls(
                d["name"],
                d["id"],
                d["due_date"],
                date.fromisoformat(d["start_date"]),
                d["completed_days"],
            )

    def __init__(
        self, name, id=None, due_date=None, start_date=None, completed_days=None
    ):
        self.name = name
        self.id = id if id else str(uuid.uuid4())
        self.due_date = due_date
        self.start_date = date.today()
        self.completed_days = completed_days if completed_days else []
        Task.instances.append(self)

    def create_daily_task(self):
        if date.today().isoformat() in self.completed_days:
            return

        task = DailyEntry(self.name, self.id)
        return task

    def obj_to_dict(self) -> dict:
        node_dict = {}
        node_dict["name"] = self.name
        node_dict["id"] = self.id
        node_dict["due_date"] = str(self.due_date)
        node_dict["start_date"] = self.start_date.isoformat()
        node_dict["completed_days"] = self.completed_days

        return node_dict

    def __repr__(self):
        return f"Task({self.name},{self.id},{self.due_date},{self.start_date},{self.completed_days}"


class DailyEntry(Task):
    def __init__(self, name, day=None):
        self.name = name
        self.day = day if day else date.today()
        self.status = "in-proggress"

    def did_today(self, parent):
        if self.status == "completed":
            return
        self.status = "completed"
        parent.completed_days.append(self.day.isoformat())

    def __repr__(self):
        return f"Daily_Task({self.name},{self.day}, {self.status})"
