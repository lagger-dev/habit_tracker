import tempfile
import unittest
from datetime import date
from pathlib import Path

from habit_tracker import storage
from habit_tracker.models import Habit


class StorageTests(unittest.TestCase):
    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "h.json"
            h = Habit("зарядка", date(2026, 1, 1), {date(2026, 1, 2), date(2026, 1, 3)})
            storage.save({h.name: h}, path)
            loaded = storage.load(path)
            self.assertEqual(loaded["зарядка"].done_dates, h.done_dates)
            self.assertEqual(loaded["зарядка"].created, date(2026, 1, 1))

    def test_missing_file_is_empty(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(storage.load(Path(d) / "nope.json"), {})


if __name__ == "__main__":
    unittest.main()
