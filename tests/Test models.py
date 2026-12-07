import unittest
from datetime import date, timedelta

from habit_tracker.models import Habit

START = date(2026, 1, 1)


class HabitModelTests(unittest.TestCase):
    def test_mark_once(self):
        h = Habit("зарядка", START)
        self.assertTrue(h.mark(START))
        self.assertFalse(h.mark(START))

    def test_cannot_mark_before_creation(self):
        h = Habit("чтение", START)
        with self.assertRaises(ValueError):
            h.mark(START - timedelta(days=1))

    def test_current_streak_counts_back_from_today(self):
        h = Habit("вода", START)
        today = START + timedelta(days=10)
        for i in range(3):
            h.mark(today - timedelta(days=i))
        self.assertEqual(h.current_streak(today), 3)

    def test_streak_survives_until_yesterday(self):
        h = Habit("вода", START)
        today = START + timedelta(days=5)
        for i in range(1, 4):
            h.mark(today - timedelta(days=i))
        self.assertEqual(h.current_streak(today), 3)

    def test_broken_streak_is_zero(self):
        h = Habit("вода", START)
        today = START + timedelta(days=5)
        h.mark(today - timedelta(days=3))
        self.assertEqual(h.current_streak(today), 0)

    def test_best_streak(self):
        h = Habit("вода", START)
        for d in (1, 2, 3, 7, 8):
            h.mark(START + timedelta(days=d))
        self.assertEqual(h.best_streak(), 3)

    def test_completion_rate_uses_days_since_creation(self):
        h = Habit("вода", START)
        today = START + timedelta(days=3)  # 4 дня с момента создания
        h.mark(START)
        h.mark(START + timedelta(days=2))
        self.assertAlmostEqual(h.completion_rate(today), 0.5)

    def test_unmark(self):
        h = Habit("вода", START)
        h.mark(START)
        self.assertTrue(h.unmark(START))
        self.assertFalse(h.unmark(START))


if __name__ == "__main__":
    unittest.main()
