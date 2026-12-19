# AI-assisted development для ABAP

Материалы презентации (90 минут, knowledge sharing) для senior ABAP-разработчиков и архитекторов и harness для работы над ней с GitHub Copilot.

## Структура

- [presentation/outline.md](presentation/outline.md) — план, источник истины.
- [presentation/decisions.md](presentation/decisions.md) — журнал решений.
- [presentation/slides/](presentation/slides/) — слайды Marp и заметки докладчика, один файл на тему. После сборки открывайте `presentation/deck.md` в Marp для просмотра всей презентации.
- `workbook/` — сценарии демо ([шаблон](workbook/_template.md)).
- `abap/src/` — код демо в формате abapGit.
- `tools/` — проверки и сборка.

Слайды «🎬 Демо» содержат краткие шаги и текстовый резерв на случай, если живой показ не состоится. Ссылки ведут на шаблон workbook: отдельные сценарии и записи ещё не готовы. Ссылки рассчитаны на собранную презентацию.

## Как работать с Copilot

| Задача | Команда в чате | Агент |
|---|---|---|
| Раскрыть тему | `/expand-topic` | `storyteller` |
| Добавить тему | `/add-topic` | `storyteller` |
| Написать слайды | `/create-slides` | `slide-writer` |
| Подготовить демо | `/design-demo` | `demo-engineer` |
| Проверить факты о SAP | `/fact-check` | `sap-fact-checker` |
| Репетиция | `/rehearse` | `rehearsal-coach` |

Одна задача — одна сессия чата. Состояние передаётся через файлы в репозитории, а не через историю чата.

## Проверки

```bash
python3 tools/check_outline.py        # нумерация и хронометраж плана
python3 tools/build_deck.py           # сборка presentation/deck.md
npx -y @abaplint/cli abaplint.json    # синтаксис ABAP и XML abapGit
```
