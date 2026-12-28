import unittest
from src.task_class import Task, Task_Library
from src.read_write import read, write
from src.logic import update_json
from pathlib import Path


class ReadWrite(unittest.TestCase):
    def setUp(self):
        self.BASE_DIR = Path(__file__).parent
        self.PATH = self.BASE_DIR / "test_storage.json"
        self.erase = write(self.PATH, {})

    def test_read_eq(self):
        self.assertEqual(read(self.PATH), {})

    def test_write_eq(self):
        node = Task("node_test")
        update_json(self.PATH, node)
        file = read(self.PATH)
        key = list(file)
        self.assertEqual(key[0], node.name)
