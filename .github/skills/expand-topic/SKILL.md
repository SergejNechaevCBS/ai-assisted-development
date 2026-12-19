---
name: expand-topic
description: "Раскрыть тему плана на 3–5 предложений"
disable-model-invocation: true
argument-hint: "номер темы"
---
Раскрой тему №${input:topic:номер темы} в `presentation/outline.md`.

Напиши 3–5 предложений: о чём тема, зачем она senior ABAP-разработчикам и архитекторам и как продолжает сквозной кейс. Если тема с 🎬, назови, что именно увидит аудитория в демо.

Последней строкой добавь `Опора: [ID], …` — источники из `presentation/sources.md`, на которых держится тема. Если их нет, сначала выполни `/research-topic`.

Не меняй другие темы и хронометраж. Запусти `python3 tools/check_outline.py`.
