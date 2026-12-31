import unittest
from src.task_class import Task
from src.read_write import read, write
from src.logic import create_task
from pathlib import Path
import tempfile
from datetime import date


class ReadWrite(unittest.TestCase):
    def setUp(self):
        Task.instances.clear()
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "tasks.json"

    def tearDown(self):
        self.tmp.cleanup()

    def test_create_task(self):
        task = create_task(self.path, "test task")

        self.assertEqual(task.name, "test task")
        self.assertIsNone(task.due_date)
        self.assertEqual(task.start_date, date.today())
        self.assertEqual(task.completed_days, [])
        self.assertTrue(self.path.exists())
