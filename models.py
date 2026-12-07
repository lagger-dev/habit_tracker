"""Модели: привычка и её отметки по датам."""
from dataclasses import dataclass, field
from datetime import date, timedelta


@dataclass
class Habit:
    name: str
    created: date
    done_dates: set = field(default_factory=set)  # множество date

    def mark(self, day: date) -> bool:
        """Отмечает день. Возвращает False, если день уже отмечен."""
        if day in self.done_dates:
            return False
        if day < self.created:
            raise ValueError("нельзя отметить день раньше создания привычки")
        self.done_dates.add(day)
        return True

    def unmark(self, day: date) -> bool:
        if day in self.done_dates:
            self.done_dates.remove(day)
            return True
        return False

    def is_done(self, day: date) -> bool:
        return day in self.done_dates

    def current_streak(self, today: date) -> int:
        """Сколько дней подряд до сегодня (или до вчера, если сегодня ещё не отмечено)."""
        day = today if today in self.done_dates else today - timedelta(days=1)
        streak = 0
        while day in self.done_dates:
            streak += 1
            day -= timedelta(days=1)
        return streak

    def best_streak(self) -> int:
        best = run = 0
        prev = None
        for day in sorted(self.done_dates):
            run = run + 1 if prev and day - prev == timedelta(days=1) else 1
            best = max(best, run)
            prev = day
        return best

    def completion_rate(self, today: date, days: int = 30) -> float:
        """Доля выполненных дней за последние `days` дней, от дня создания."""
        start = max(self.created, today - timedelta(days=days - 1))
        total = (today - start).days + 1
        if total <= 0:
            return 0.0
        done = sum(1 for d in self.done_dates if start <= d <= today)
        return done / total
