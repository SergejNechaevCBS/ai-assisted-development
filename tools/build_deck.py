"""Собирает presentation/slides/NN-*.md в один Marp-файл presentation/deck.md.

Использование: python3 tools/build_deck.py [--lang en]
  --lang en — английская версия: presentation/en/slides → presentation/en/deck.md.
"""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRESENTATION = ROOT / "presentation"
THEME = PRESENTATION / "theme.css"
SLIDE_FILE_RE = re.compile(r"^(\d{2})-[a-z0-9-]+\.md$")

LANGS = {
    "ru": {"dir": PRESENTATION, "title": "AI-assisted development для ABAP", "theme_strings": {}},
    "en": {
        "dir": PRESENTATION / "en",
        "title": "AI-assisted development for ABAP",
        "theme_strings": {'content: "ДЕМО";': 'content: "DEMO";'},
    },
}


def front_matter(lang: dict) -> str:
    """Встраивает presentation/theme.css в директиву style, чтобы тема работала без настроек Marp."""
    head = f"---\nmarp: true\ntheme: default\npaginate: true\ntitle: {lang['title']}\nfooter: {lang['title']}\n"
    if not THEME.exists():
        return head + "---\n"
    css = THEME.read_text(encoding="utf-8").rstrip()
    for old, new in lang["theme_strings"].items():
        css = css.replace(old, new)
    style = "\n".join(f"  {line}" if line else "" for line in css.splitlines())
    return f"{head}style: |\n{style}\n---\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lang", choices=sorted(LANGS), default="ru")
    lang = LANGS[parser.parse_args().lang]
    slides = lang["dir"] / "slides"
    deck = lang["dir"] / "deck.md"
    errors: list[str] = []
    parts: list[str] = []
    seen: dict[str, str] = {}

    for path in sorted(slides.glob("*.md")):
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
        print(f"Слайдов пока нет: {slides.relative_to(ROOT)}/NN-slug.md.")
        return 0

    deck.write_text(front_matter(lang) + "\n" + "\n\n---\n\n".join(parts) + "\n", encoding="utf-8")
    print(f"Собрано тем: {len(parts)} → {deck.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
