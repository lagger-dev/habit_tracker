import tempfile
import unittest
from datetime import date
from pathlib import Path

from habit_tracker import cli


class CliTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.file = Path(self.dir.name) / "data.json"
        self.today = date(2026, 1, 10)

    def tearDown(self):
        self.dir.cleanup()

    def run_cli(self, *argv):
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            cli.main(["--file", str(self.file), *argv], today=self.today)
        return buf.getvalue().strip()

    def test_full_flow(self):
        self.assertIn("Добавлено", self.run_cli("add", "зарядка"))
        self.assertIn("Отмечено", self.run_cli("done", "зарядка"))
        self.assertIn("Уже отмечено", self.run_cli("done", "зарядка"))
        out = self.run_cli("list")
        self.assertIn("зарядка", out)
        self.assertIn("серия   1", out)

    def test_done_with_date_and_undo(self):
        self.run_cli("add", "чтение")
        self.assertIn("2026-01-10", self.run_cli("done", "чтение", "--date", "2026-01-10"))
        self.assertIn("снята", self.run_cli("undo", "чтение", "--date", "2026-01-10"))
        self.assertIn("раньше создания", self.run_cli("done", "чтение", "--date", "2026-01-08"))

    def test_unknown_habit(self):
        self.assertIn("Нет привычки", self.run_cli("done", "нет"))

    def test_remove(self):
        self.run_cli("add", "вода")
        self.assertIn("Удалено", self.run_cli("remove", "вода"))
        self.assertIn("пока нет", self.run_cli("list"))


if __name__ == "__main__":
    unittest.main()
