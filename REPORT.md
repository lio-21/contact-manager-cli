# Отчёт по итоговому проекту

## 1. Титульная часть
- **Название проекта:** Contact Manager CLI — система управления контактами
- **Предметная область:** № 6 «Система управления контактами»
- **Тип данных:** `list[dict]`
- **Формат входного файла:** `.json`
- **Автор:** [Клещевич Лев Викторович / ИТ-4]
- **Группа:** [ИТ / 4]
 **Дата:** [19.12.2026 / заглушка]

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