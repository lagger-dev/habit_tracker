"""Подсчёты для отчёта: строки и полоска по дням."""
from datetime import date, timedelta

from .models import Habit


def week_strip(habit: Habit, today: date, days: int = 14) -> str:
    """Полоска за последние дни: ● выполнено, ○ нет."""
    cells = []
    for offset in range(days - 1, -1, -1):
        day = today - timedelta(days=offset)
        if day < habit.created:
            cells.append(" ")
        else:
            cells.append("●" if habit.is_done(day) else "○")
    return "".join(cells)


def summary_line(habit: Habit, today: date) -> str:
    rate = habit.completion_rate(today) * 100
    return (
        f"{habit.name:<20} серия {habit.current_streak(today):>3} дн. "
        f"(рекорд {habit.best_streak():>3})  за 30 дней {rate:5.1f}%  {week_strip(habit, today)}"
    )
