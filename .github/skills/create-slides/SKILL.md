---
name: create-slides
description: "Написать слайды и заметки докладчика для темы"
disable-model-invocation: true
argument-hint: "номер темы"
---
Напиши слайды для темы №${input:topic:номер темы} из `presentation/outline.md` с помощью агента `slide-writer`.

1. Проверь строку «Опора» темы. Если источников нет или их мало для ключевых утверждений, сначала выполни `/research-topic`.
2. Следуй `slides.instructions.md`: сюжет → визуал (SVG, цифра, цитата, схема) → заметки со ссылками `[ID]`.
3. Если у темы есть демо, сошлись на сценарий в `workbook/`; если сценария ещё нет, оставь на слайде «🎬 Демо» пометку `TODO: workbook`.
4. Запусти `python3 tools/check_slides.py NN` и `python3 tools/build_deck.py`.
