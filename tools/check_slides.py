"""Проверяет темы presentation/slides: опору на источники из sources.md и визуальность слайдов.

Использование: python3 tools/check_slides.py [NN ...]  (без аргументов — все темы).
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRESENTATION = ROOT / "presentation"
SLIDES = PRESENTATION / "slides"
SOURCES = PRESENTATION / "sources.md"

SOURCE_ROW_RE = re.compile(r"^\|\s*([A-Z]\d{2,3})\s*\|(.+)\|\s*$")
CITE_RE = re.compile(r"\[([A-Z]\d{2,3})\]")
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
CODE_RE = re.compile(r"```.*?```", re.S)
IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
NO_SOURCES_MARK = "sources: none"

STATEMENT_MAX_WORDS = 12
VISUAL_SLIDE_MAX_WORDS = 30


def load_sources() -> tuple[set[str], list[str]]:
    errors: list[str] = []
    ids: set[str] = set()
    if not SOURCES.exists():
        return ids, ["presentation/sources.md не найден."]
    for line in SOURCES.read_text(encoding="utf-8").splitlines():
        match = SOURCE_ROW_RE.match(line)
        if not match:
            continue
        source_id = match.group(1)
        if source_id in ids:
            errors.append(f"sources.md: ID {source_id} повторяется.")
        ids.add(source_id)
        if "http" not in match.group(2):
            errors.append(f"sources.md: у {source_id} нет URL.")
    return ids, errors


def body_words(body: str) -> int:
    text = CODE_RE.sub("", body)
    words = 0
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith(("#", ">", "![")) or re.fullmatch(r"[|\-: ]+", line):
            continue
        line = re.sub(r"[*_`|]", " ", line)
        words += len(re.findall(r"[\wА-Яа-яЁё][\w\-А-Яа-яЁё./%]*", line))
    return words


def check_slide(name: str, index: int, raw: str) -> list[str]:
    errors: list[str] = []
    where = f"{name}, слайд {index}"
    body = COMMENT_RE.sub("", raw)
    if "_class: demo" in raw or "_class: cover" in raw:
        return errors

    for target in IMAGE_RE.findall(body):
        if not target.startswith("http") and not (PRESENTATION / target).exists():
            errors.append(f"{where}: нет файла {target}.")

    has_visual = bool(IMAGE_RE.search(body) or CODE_RE.search(body) or re.search(r"^>", body, re.M))
    words = body_words(body)
    if not has_visual and words > STATEMENT_MAX_WORDS:
        errors.append(
            f"{where}: {words} слов без визуала. Нужна схема, цифра, цитата или код; "
            f"текстовый слайд-утверждение — не больше {STATEMENT_MAX_WORDS} слов."
        )
    elif has_visual and words > VISUAL_SLIDE_MAX_WORDS:
        errors.append(f"{where}: {words} слов текста рядом с визуалом, максимум {VISUAL_SLIDE_MAX_WORDS}.")

    needs_footer = re.search(r"^>", body, re.M) or re.search(r"\d\s?%", body)
    if needs_footer and "_footer:" not in raw:
        errors.append(f"{where}: цитата или цифра без подписи источника (<!-- _footer: \"Источник: …\" -->).")
    return errors


def check_topic(path: Path, source_ids: set[str]) -> list[str]:
    errors: list[str] = []
    content = path.read_text(encoding="utf-8")
    cited = set(CITE_RE.findall(content))
    for source_id in sorted(cited - source_ids):
        errors.append(f"{path.name}: ссылка [{source_id}] не найдена в sources.md.")
    if not cited and NO_SOURCES_MARK not in content:
        errors.append(
            f"{path.name}: нет ни одной ссылки на источник [ID]. "
            f"Если тема только про синтетический кейс, пометь её «<!-- {NO_SOURCES_MARK} — причина -->»."
        )
    for index, raw in enumerate(re.split(r"\n---\n", content), start=1):
        errors.extend(check_slide(path.name, index, raw))
    return errors


def main(argv: list[str]) -> int:
    source_ids, errors = load_sources()
    wanted = {arg.zfill(2) for arg in argv}
    topics = [
        path
        for path in sorted(SLIDES.glob("[0-9][0-9]-*.md"))
        if path.name[:2] != "00" and (not wanted or path.name[:2] in wanted)
    ]
    if wanted and len(topics) != len(wanted):
        errors.append(f"Не найдены темы: {sorted(wanted - {p.name[:2] for p in topics})}.")
    for path in topics:
        errors.extend(check_topic(path, source_ids))

    for error in errors:
        print(f"ОШИБКА: {error}", file=sys.stderr)
    print(f"Источников в реестре: {len(source_ids)}; проверено тем: {len(topics)}; ошибок: {len(errors)}.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
