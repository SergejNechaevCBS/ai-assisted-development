---
name: abap-test-isolation
description: "Паттерны ABAP Unit с изоляцией зависимостей (OSQL, CDS, cl_abap_testdouble, RAP test doubles) на синтетических данных. Используй при написании тестов для демо и при подготовке тем про TDD и безопасность."
---
# ABAP Unit с изоляцией зависимостей

Цель — тесты, которые работают на синтетических данных в dev-системе и не читают реальные таблицы. Это и мера качества, и мера безопасности: AI не нужен доступ к продуктиву (тема 19).

## Выбор механизма

| Зависимость | Механизм |
|---|---|
| ABAP SQL к таблицам и CDS из тестируемого кода | `cl_osql_test_environment` |
| Логика самой CDS-сущности (join, фильтр, вычисляемые поля) | `cl_cds_test_environment` |
| Класс или интерфейс | `cl_abap_testdouble` или ручной double через интерфейс |
| RAP BO через EML | `cl_botd_txbufdbl_bo_test_env`, `cl_botd_mockemlapi_bo_test_env` ⚠️ проверить API и доступность на релизе через `sap-fact-checker` |

## Паттерн: OSQL test double

```abap
CLASS ltc_open_items DEFINITION FINAL FOR TESTING
  DURATION SHORT RISK LEVEL HARMLESS.

  PRIVATE SECTION.
    CLASS-DATA sql_environment TYPE REF TO if_osql_test_environment.
    DATA cut TYPE REF TO zcl_demo_open_items.

    CLASS-METHODS class_setup.
    CLASS-METHODS class_teardown.
    METHODS setup.
    METHODS partially_delivered_is_listed FOR TESTING.
ENDCLASS.

CLASS ltc_open_items IMPLEMENTATION.
  METHOD class_setup.
    sql_environment = cl_osql_test_environment=>create(
      i_dependency_list = VALUE #( ( 'ZDEMO_ITEM' ) ( 'ZDEMO_DELIVERY' ) ) ).
  ENDMETHOD.

  METHOD class_teardown.
    sql_environment->destroy( ).
  ENDMETHOD.

  METHOD setup.
    sql_environment->clear_doubles( ).
    cut = NEW #( ).
  ENDMETHOD.

  METHOD partially_delivered_is_listed.
    " given: ordered 10, delivered 4
    ...insert_test_data( ) для каждой таблицы...
    " when
    DATA(result) = cut->get_open_items( ).
    " then
    cl_abap_unit_assert=>assert_equals( exp = 1 act = lines( result ) ).
  ENDMETHOD.
ENDCLASS.
```

Для CDS — то же самое, но окружение создаётся `cl_cds_test_environment=>create( i_for_entity = 'ZI_DEMO_OPEN_ITEM' )`, а тестовые данные вставляются для источников сущности.

## Правила

- Одно поведение — один тест. Имя теста описывает поведение: `partially_delivered_is_listed`.
- Структура given / when / then.
- Тестовые данные — минимальные и синтетические, прямо в тесте.
- Для сквозного кейса обязательно три случая: не отгружена, отгружена частично, отгружена полностью.
- В TDD-демо тест пишется до исправления и сначала падает. Проверь это, а не предполагай.
- Legacy-код с FORM-подпрограммами не тестируй напрямую: вынеси логику в класс и тестируй его.
- После `COMMIT ENTITIES` `ROLLBACK ENTITIES` данные не откатит. Для RAP используй test doubles, а не реальные таблицы.
