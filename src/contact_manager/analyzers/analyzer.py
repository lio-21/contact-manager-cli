"""Класс-анализатор контактов."""

import logging

from ..decorators.tools import count_calls, log_calls, measure_time

logger = logging.getLogger("contact_manager")


class ContactAnalyzer:
    """Анализирует список контактов."""

    def __init__(self, contacts):
        """Сохраняет копию списка контактов."""
        if not isinstance(contacts, list) or not all(isinstance(c, dict) for c in contacts):
            raise ValueError("Контакты должны быть списком словарей")
        self._contacts = [dict(c) for c in contacts]

    @property
    def contacts(self):
        """Копия списка контактов."""
        return [dict(c) for c in self._contacts]

    def __len__(self):
        """Количество контактов."""
        return len(self._contacts)

    def __str__(self):
        """Текстовое представление."""
        return f"ContactAnalyzer(всего={len(self)})"

    def __iter__(self):
        """Итерация по контактам."""
        return iter(self._contacts)

    @classmethod
    def from_json_data(cls, data):
        """Альтернативный конструктор из JSON-списка."""
        return cls(data)

    @classmethod
    def from_single(cls, contact):
        """Альтернативный конструктор из одного контакта."""
        return cls([contact])

    @log_calls
    @measure_time
    def __call__(self, group=None):
        """Возвращает статистику; можно фильтровать по группе."""
        if group is None:
            return self.summary()
        target = group.lower()
        filtered = [c for c in self._contacts if str(c.get("group", "")).lower() == target]
        return ContactAnalyzer(filtered).summary()

    @count_calls
    def summary(self):
        """Сводка: всего, активных, средний рейтинг."""
        total = len(self._contacts)
        active = sum(1 for c in self._contacts if c.get("active", True))
        ratings = [float(c.get("rating", 0)) for c in self._contacts]
        avg = sum(ratings) / total if total else 0.0  # защита от деления на ноль
        return {
            "total": total,
            "active": active,
            "average_rating": round(avg, 2),
            "groups": len({c.get("group", "") for c in self._contacts}),
        }

    def group_counts(self):
        """Сколько контактов в каждой группе."""
        counts = {}
        for c in self._contacts:
            g = str(c.get("group", "general")).lower()
            counts[g] = counts.get(g, 0) + 1
        return counts

    def top_companies(self, limit=3):
        """Самые частые компании."""
        counts = {}
        for c in self._contacts:
            comp = str(c.get("company", "Unknown"))
            counts[comp] = counts.get(comp, 0) + 1
        return sorted(counts.items(), key=lambda x: x[1], reverse=True)[:limit]