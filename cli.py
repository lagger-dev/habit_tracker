"""Командная строка: разбор аргументов и вывод."""
import argparse
import sys
from datetime import date
from pathlib import Path

from . import storage
from .models import Habit
from .stats import summary_line


def cmd_add(habits, args, today):
    name = " ".join(args.name).strip()
    if not name:
        return "Напиши название привычки."
    if name in habits:
        return f"Привычка «{name}» уже есть."
    habits[name] = Habit(name=name, created=today)
    return f"Добавлено: {name}"


def cmd_done(habits, args, today):
    habit = habits.get(args.name)
    if not habit:
        return f"Нет привычки «{args.name}». Список: habit list"
    day = date.fromisoformat(args.date) if args.date else today
    try:
        ok = habit.mark(day)
    except ValueError as e:
        return str(e)
    return f"Отмечено: {habit.name} за {day.isoformat()}" if ok else "Уже отмечено."


def cmd_undo(habits, args, today):
    habit = habits.get(args.name)
    if not habit:
        return f"Нет привычки «{args.name}»."
    day = date.fromisoformat(args.date) if args.date else today
    return "Отметка снята." if habit.unmark(day) else "Такой отметки не было."


def cmd_remove(habits, args, today):
    if habits.pop(args.name, None) is None:
        return f"Нет привычки «{args.name}»."
    return f"Удалено: {args.name}"


def cmd_list(habits, args, today):
    if not habits:
        return "Привычек пока нет. Добавь: habit add «зарядка»"
    return "\n".join(summary_line(h, today) for h in sorted(habits.values(), key=lambda h: h.name))


COMMANDS = {
    "add": cmd_add,
    "done": cmd_done,
    "undo": cmd_undo,
    "remove": cmd_remove,
    "list": cmd_list,
}


def build_parser():
    p = argparse.ArgumentParser(prog="habit", description="Трекер привычек в терминале")
    p.add_argument("--file", type=Path, default=storage.DEFAULT_PATH, help="файл с данными")
    sub = p.add_subparsers(dest="command", required=True)

    a = sub.add_parser("add", help="добавить привычку")
    a.add_argument("name", nargs="+")

    d = sub.add_parser("done", help="отметить выполненной (сегодня или за дату)")
    d.add_argument("name")
    d.add_argument("--date", help="дата ГГГГ-ММ-ДД")

    u = sub.add_parser("undo", help="снять отметку")
    u.add_argument("name")
    u.add_argument("--date", help="дата ГГГГ-ММ-ДД")

    r = sub.add_parser("remove", help="удалить привычку")
    r.add_argument("name")

    sub.add_parser("list", help="показать привычки и серии")
    return p


def main(argv=None, today=None):
    args = build_parser().parse_args(argv)
    today = today or date.today()
    habits = storage.load(args.file)
    try:
        message = COMMANDS[args.command](habits, args, today)
    except ValueError:
        sys.exit("Дата должна быть в формате ГГГГ-ММ-ДД, например 2026-12-01.")
    if args.command != "list":
        storage.save(habits, args.file)
    print(message)


if __name__ == "__main__":
    main()
