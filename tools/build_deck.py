"""Собирает presentation/slides/NN-*.md в один Marp-файл presentation/deck.md."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLIDES = ROOT / "presentation" / "slides"
DECK = ROOT / "presentation" / "deck.md"
THEME = ROOT / "presentation" / "theme.css"
SLIDE_FILE_RE = re.compile(r"^(\d{2})-[a-z0-9-]+\.md$")

FRONT_MATTER = """---
marp: true
theme: default
paginate: true
title: AI-assisted development для ABAP
footer: AI-assisted development для ABAP
"""


def front_matter() -> str:
    """Встраивает presentation/theme.css в директиву style, чтобы тема работала без настроек Marp."""
    if not THEME.exists():
        return FRONT_MATTER + "---\n"
    css = THEME.read_text(encoding="utf-8").rstrip()
    style = "\n".join(f"  {line}" if line else "" for line in css.splitlines())
    return f"{FRONT_MATTER}style: |\n{style}\n---\n"


def main() -> int:
    errors: list[str] = []
    parts: list[str] = []
    seen: dict[str, str] = {}

    for path in sorted(SLIDES.glob("*.md")):
        match = SLIDE_FILE_RE.match(path.name)
        if not match:
            errors.append(f"{path.name}: имя должно быть вида NN-slug.md.")
            continue
        if match.group(1) in seen:
            errors.append(f"{path.name}: номер темы уже занят файлом {seen[match.group(1)]}.")
        seen[match.group(1)] = path.name

        content = path.read_text(encoding="utf-8").strip()
        if content.startswith("---\n") and "marp:" in content.split("\n---", 2)[0]:
            errors.append(f"{path.name}: front matter не нужен, его добавляет сборка.")
            continue
        parts.append(content)

    for error in errors:
        print(f"ОШИБКА: {error}", file=sys.stderr)
    if errors:
        return 1

    if not parts:
        print("Слайдов пока нет: presentation/slides/NN-slug.md.")
        return 0

    DECK.write_text(front_matter() + "\n" + "\n\n---\n\n".join(parts) + "\n", encoding="utf-8")
    print(f"Собрано тем: {len(parts)} → {DECK.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
