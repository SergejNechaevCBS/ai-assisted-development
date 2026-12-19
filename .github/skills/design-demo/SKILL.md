---
name: design-demo
description: "Спроектировать демо: сценарий в workbook и ABAP-объекты"
disable-model-invocation: true
argument-hint: "номер темы с 🎬"
---
Подготовь демо для темы №${input:topic:номер темы} из `presentation/outline.md`.

1. Сначала покажи план: тезис демо, шаги, список ABAP-объектов (новые и переиспользуемые). Дождись подтверждения.
2. Затем создай `workbook/DNN-slug.md` и объекты в `abap/src/`.
3. Запусти abaplint и дай чек-лист проверки в SAP.
