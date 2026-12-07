"""Сохранение привычек в JSON-файл. Запись атомарная: сначала во временный файл."""
import json
import os
from datetime import date
from pathlib import Path

from .models import Habit

DEFAULT_PATH = Path.home() / ".habit_tracker.json"


def _to_dict(habit: Habit) -> dict:
    return {
        "name": habit.name,
        "created": habit.created.isoformat(),
        "done": sorted(d.isoformat() for d in habit.done_dates),
    }


def _from_dict(data: dict) -> Habit:
    return Habit(
        name=data["name"],
        created=date.fromisoformat(data["created"]),
        done_dates={date.fromisoformat(d) for d in data.get("done", [])},
    )


def load(path: Path = DEFAULT_PATH) -> dict:
    """Возвращает словарь {имя: Habit}. Если файла нет, возвращает пустой."""
    if not path.exists():
        return {}
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)
    habits = [_from_dict(h) for h in raw.get("habits", [])]
    return {h.name: h for h in habits}


def save(habits: dict, path: Path = DEFAULT_PATH) -> None:
    payload = {"habits": [_to_dict(h) for h in sorted(habits.values(), key=lambda h: h.name)]}
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)
