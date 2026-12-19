# Отчёт по итоговому проекту

## 1. Титульная часть
- **Название проекта:** Contact Manager CLI — система управления контактами
- **Предметная область:** № 6 «Система управления контактами»
- **Тип данных:** `list[dict]`
- **Формат входного файла:** `.json`
- **Автор:** Клещевич Лев Викторович
- **Группа:** ИТ-4
 **Дата:** 19.12.2026

## 2. Описание предметной области
Утилита предназначена для обработки и анализа базы контактов, хранящейся в JSON-файле. Входные данные — список словарей с полями `id`, `name`, `email`, `company`, `group`, `active`, `rating`.

Программа позволяет:
- нормализовать контактные данные (email, группу, рейтинг, активность);
- фильтровать контакты по группе и минимальному рейтингу;
- сортировать по имени, компании, группе, рейтингу или id;
- строить сводную аналитику и статистику по группам и компаниям.

## 3. Архитектура проекта
- `main.py` — CLI на `argparse`: `--input`, `--output`, `--mode`, `--verbose`, `--group`, `--min-rating`, `--sort-by`, `--help`; коды выхода 0/1/2/3.
- `src/contact_manager/logger.py` — `setup_logging()`: логи в консоль и `data/app.log` (режим `a`), уровни DEBUG/INFO/ERROR; `--verbose` включает DEBUG.
- `src/contact_manager/decorators/tools.py` — `@log_calls`, `@count_calls`, новый `@measure_time` (все с `functools.wraps`).
- `src/contact_manager/factories/transformers.py` — 4 фабрики-замыкания: `make_group_filter`, `make_rating_filter`, `make_sorter`, `make_normalizer`.
- `src/contact_manager/analyzers/analyzer.py` — класс `ContactAnalyzer`: инкапсуляция, `__len__`, `__str__`, `__iter__`, `__call__`, альтернативные конструкторы `@classmethod` `from_json_data` и `from_single`.
- `src/contact_manager/pipeline/processor.py` — класс-конвейер `ContactPipeline`, `load_contacts`, `save_result`, `run_workflow`; чтение/запись через `pathlib`.
- `tests/` — юнит-тесты (`test_factories.py`, `test_analyzers.py`, `test_pipeline.py`).

## 4. Результаты тестирования
Команда запуска:
```powershell
python -m pytest -v
python -m pytest --cov=src/contact_manager --cov-report=term-missing
```
- **17 passed in 0.19s** — все тесты проходят.
- **Покрытие кода: 89%** (212 инструкций, пропущено 23) при требовании не менее 70%.

Распределение покрытия по модулям:
- `src/contact_manager/__init__.py` — 100%;
- `analyzers/analyzer.py` — 90%;
- `decorators/tools.py` — 100%;
- `factories/transformers.py` — 100%;
- `pipeline/processor.py` — 94%;
- `logger.py` — 18%.

Тестами покрыты фабрики-замыкания, декораторы, конвейер, `@classmethod`, магические методы и граничные случаи: пустой список контактов (защита от деления на ноль), несуществующий файл, некорректный JSON, неверная структура данных.

## 5. Результаты профилирования

Команда запуска:

    python examples/profile_demo.py

Результаты `cProfile` (топ-5 функций по cumulative time):
- всего **29133 вызова функций за 0.017 с**;
- основное время приходится на обёртки декораторов (`decorators/tools.py`), метод `ContactPipeline.run()` (`pipeline/processor.py`) и нормализацию (`factories/transformers.py: normalize_list / normalize_one`).

Результаты `timeit` (20 запусков):
- `make_normalizer`: **0.0465 с**;
- `make_group_filter`: **0.0053 с**.

Сравнение режимов работы утилиты:
- `process`: **0.0045 с**;
- `analyze`: **0.0052 с**;
- `stats`: **0.0054 с**.

Сравнение оптимизации (30 запусков):
- наивная фильтрация с повторной нормализацией в цикле: **0.0138 с**;
- фильтрация по заранее нормализованным данным: **0.0120 с**;
- ускорение: **1.15x**.

Рекомендация по оптимизации: выполнять нормализацию полей (`strip().lower()`) один раз на шаге `make_normalizer` конвейера, а затем фильтровать и сортировать по уже нормализованным значениям без повторных строковых операций.

## 6. Выводы

В ходе выполнения проекта реализована модульная консольная утилита на Python для обработки JSON-базы контактов. Выполнены все требования ТЗ:
- применены ООП, инкапсуляция и магические методы;
- реализованы 4 фабрики-замыкания и класс-конвейер;
- добавлены декораторы `@log_calls`, `@count_calls` и новый `@measure_time` с `functools.wraps`;
- реализованы 2 альтернативных конструктора через `@classmethod`;
- настроен CLI на `argparse` с режимами `process`, `analyze`, `stats` и кодами выхода 0/1/2/3;
- настроено логирование в консоль и `data/app.log` в режиме дописывания без `print()` в `src/`;
- написано 17 юнит-тестов с покрытием 89%;
- выполнено профилирование через `cProfile` и `timeit` с рекомендацией по оптимизации (ускорение 1.15x);
- проект опубликован на GitHub с историей коммитов и ветками `feature/factories` и `feature/tests`.

Возможные направления развития: повысить покрытие `logger.py`, добавить экспорт в CSV, настроить CI через GitHub Actions.
