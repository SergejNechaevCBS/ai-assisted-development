"""Проверяет presentation/outline.md: нумерацию, хронометраж актов и общий итог."""

import re
import sys
from pathlib import Path

OUTLINE = Path(__file__).resolve().parent.parent / "presentation" / "outline.md"
FORBIDDEN_TOPICS = ("code review",)

TOTAL_RE = re.compile(r"^Длительность:\s*(\d+)\s*мин", re.MULTILINE)
ACT_RE = re.compile(r"^## (Акт .+?) — (\d+) мин\s*$")
ROW_RE = re.compile(r"^\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(\d+)\s*\|\s*$")


def check(text: str) -> list[str]:
    errors: list[str] = []

    total_match = TOTAL_RE.search(text)
    if not total_match:
        return ["Не найдена строка «Длительность: N мин»."]
    declared_total = int(total_match.group(1))

    acts: list[tuple[str, int, list[tuple[int, str, int]]]] = []
    for line in text.split("\n# Наполнение тем")[0].splitlines():
        if act := ACT_RE.match(line):
            acts.append((act.group(1), int(act.group(2)), []))
        elif (row := ROW_RE.match(line)) and acts:
            acts[-1][2].append((int(row.group(1)), row.group(2), int(row.group(3))))

    if not acts:
        return ["Не найдены заголовки актов «## Акт N. ... — M мин»."]

    expected_number = 1
    actual_total = 0
    for act_name, act_minutes, topics in acts:
        topic_minutes = sum(minutes for _, _, minutes in topics)
        actual_total += topic_minutes
        if topic_minutes != act_minutes:
            errors.append(f"{act_name}: заявлено {act_minutes} мин, сумма тем {topic_minutes} мин.")
        for number, title, _ in topics:
            if number != expected_number:
                errors.append(f"Тема «{title}»: номер {number}, ожидался {expected_number}.")
            expected_number = number + 1
            if any(word in title.lower() for word in FORBIDDEN_TOPICS):
                errors.append(f"Тема {number} «{title}»: Code Review исключён из сессии.")

    if actual_total != declared_total:
        errors.append(f"Итого: заявлено {declared_total} мин, сумма тем {actual_total} мин.")

    topic_count = expected_number - 1
    for number in range(1, topic_count + 1):
        if not re.search(rf"^### {number}\. ", text, re.MULTILINE):
            errors.append(f"Нет наполнения для темы {number} («### {number}. ...»).")

    demo_count = sum(1 for _, _, topics in acts for _, title, _ in topics if "🎬" in title)
    print(f"Тем: {topic_count}, демо: {demo_count}, итого: {actual_total} из {declared_total} мин.")
    for act_name, act_minutes, topics in acts:
        print(f"  {act_name}: {act_minutes} мин, тем: {len(topics)}")
    return errors


def main() -> int:
    errors = check(OUTLINE.read_text(encoding="utf-8"))
    for error in errors:
        print(f"ОШИБКА: {error}", file=sys.stderr)
    if not errors:
        print("OK")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
