---
name: fact-check
description: "Проверить утверждения о SAP в файле презентации"
disable-model-invocation: true
argument-hint: "путь к файлу"
---
Проверь фактические утверждения о SAP в `${input:file:путь к файлу, например presentation/slides/12-tdd.md}`.

Целевая система — S/4HANA on-premise / Private Cloud. Верни таблицу результатов; файл не меняй.
