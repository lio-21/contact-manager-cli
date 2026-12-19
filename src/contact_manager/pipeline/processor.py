"""Конвейер обработки, чтение и запись JSON."""

import json
import logging
from pathlib import Path

from ..analyzers.analyzer import ContactAnalyzer
from ..decorators.tools import log_calls, measure_time
from ..factories.transformers import (
    make_group_filter,
    make_normalizer,
    make_rating_filter,
    make_sorter,
)

logger = logging.getLogger("contact_manager")


class ContactPipeline:
    """Последовательно применяет функции-шаги к списку контактов."""

    def __init__(self, steps=None):
        """Создаёт конвейер со списком шагов."""
        self._steps = list(steps) if steps else []

    @classmethod
    def from_steps(cls, *steps):
        """Альтернативный конструктор из набора шагов."""
        return cls(list(steps))

    def add_step(self, step):
        """Добавляет шаг."""
        if not callable(step):
            raise TypeError("Шаг должен быть функцией")
        self._steps.append(step)
        return self

    def __len__(self):
        """Число шагов."""
        return len(self._steps)

    def __str__(self):
        """Текстовое представление."""
        return f"ContactPipeline(шагов={len(self._steps)})"

    @log_calls
    @measure_time
    def run(self, contacts):
        """Выполняет все шаги по очереди."""
        data = list(contacts)
        for step in self._steps:
            data = step(data)
        return data


def load_contacts(path):
    """Читает JSON-файл через pathlib и проверяет структуру."""
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Файл не найден: {file_path}")
    try:
        with file_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Некорректный JSON: {exc}") from exc
    if not isinstance(data, list) or not all(isinstance(x, dict) for x in data):
        raise ValueError("Ожидался список словарей")
    logger.info("Загружено контактов: %d", len(data))
    return data


def save_result(data, path):
    """Сохраняет результат в JSON через pathlib."""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    logger.info("Результат сохранён: %s", file_path)


def run_workflow(mode, input_path, output_path, group=None, min_rating=None, sort_by=None):
    """Общая логика для всех режимов CLI."""
    logger.info("Запуск режима %s", mode)
    contacts = load_contacts(input_path)

    pipeline = ContactPipeline.from_steps(make_normalizer())
    if group:
        pipeline.add_step(make_group_filter(group))
    if min_rating is not None:
        pipeline.add_step(make_rating_filter(min_rating))
    if sort_by:
        pipeline.add_step(make_sorter(sort_by))

    processed = pipeline.run(contacts)
    analyzer = ContactAnalyzer(processed)

    if mode == "process":
        result = processed
    elif mode == "analyze":
        result = analyzer.summary()
    elif mode == "stats":
        result = {
            "summary": analyzer.summary(),
            "groups": analyzer.group_counts(),
            "top_companies": analyzer.top_companies(),
        }
    else:
        raise ValueError(f"Неизвестный режим: {mode}")

    save_result(result, output_path)
    return result