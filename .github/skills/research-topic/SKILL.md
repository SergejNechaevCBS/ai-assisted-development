---
name: research-topic
description: "Найти источники для темы и пополнить presentation/sources.md"
disable-model-invocation: true
argument-hint: "номер темы"
---
Найди источники для темы №${input:topic:номер темы} из `presentation/outline.md` с помощью агента `researcher` (утверждения о SAP — `sap-fact-checker`).

Добавь проверенные источники в `presentation/sources.md` и строку `Опора: [ID], …` в наполнение темы в `outline.md`. Верни список: факт → какой слайд он подкрепит и как его визуализировать.
