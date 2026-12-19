---
name: abapgit-serialization
description: "Как создавать ABAP-объекты в формате abapGit (имена файлов, XML-метаданные, шаблоны), чтобы докладчик мог сделать pull в SAP. Используй при создании или изменении файлов в abap/src/."
---
# ABAP-объекты в формате abapGit

Репозиторий настроен в `.abapgit.xml`: `STARTING_FOLDER = /abap/src/`, язык оригинала — `E`. abapGit импортирует только файлы внутри этой папки.

## Имена файлов

Имя объекта — в нижнем регистре, затем тип объекта.

| Объект | Файлы |
|---|---|
| Пакет | `package.devc.xml` (в корне папки пакета) |
| Программа | `zr_demo_x.prog.abap`, `zr_demo_x.prog.xml` |
| Класс | `zcl_demo_x.clas.abap`, `zcl_demo_x.clas.xml` |
| Тесты класса | `zcl_demo_x.clas.testclasses.abap` |
| Локальные типы класса | `zcl_demo_x.clas.locals_def.abap`, `.locals_imp.abap` |
| Интерфейс | `zif_demo_x.intf.abap`, `zif_demo_x.intf.xml` |
| Таблица | `zdemo_x.tabl.xml` |
| CDS view entity | `zi_demo_x.ddls.asddls`, `zi_demo_x.ddls.xml` |
| Metadata extension | `zc_demo_x.ddlx.asddlxs`, `zc_demo_x.ddlx.xml` |
| Behavior definition | `zi_demo_x.bdef.asbdef`, `zi_demo_x.bdef.xml` |
| Service definition | `zui_demo_x.srvd.srvdsrv`, `zui_demo_x.srvd.xml` |

Service binding (`.srvb.xml`) **не генерируй**: докладчик создаёт его в ADT. Это часть сюжета темы 16.

## Шаблоны XML

В [templates/](templates/) лежат шаблоны для `PROG`, `CLAS`, `DEVC`, `TABL` и `DDLS`. Замени `{{...}}` на значения.

- `TABL`: поля только через существующие data elements (`ROLLNAME` + `COMPTYPE E`). Встроенные типы в XML сложнее и чаще ломают импорт.
- `DDLS`: `SOURCE_TYPE W` — CDS view entity ⚠️ проверить на целевом релизе.

## Эталон надёжнее шаблона

Шаблоны — отправная точка. Если сомневаешься в XML объекта, попроси докладчика создать один такой объект в SAP и выгрузить через abapGit. Положи результат в `abap/reference/` и бери его за образец.

## Проверка

1. `npx -y @abaplint/cli abaplint.json` — синтаксис и согласованность файлов.
2. Докладчик: pull в abapGit → активация → проверка. Только это подтверждает, что объект создаётся.
