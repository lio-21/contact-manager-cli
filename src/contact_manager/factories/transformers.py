"""Фабрики-замыкания для фильтрации и преобразования контактов."""

import logging

logger = logging.getLogger("contact_manager")


def make_group_filter(group_name):
    """Возвращает функцию-фильтр по группе (без учёта регистра)."""
    target = group_name.strip().lower()

    def filter_group(contacts):
        logger.debug("Фильтр по группе %s", group_name)
        return [c for c in contacts if str(c.get("group", "")).lower() == target]

    return filter_group


def make_rating_filter(min_rating):
    """Возвращает функцию-фильтр по минимальному рейтингу."""
    threshold = float(min_rating)

    def filter_rating(contacts):
        logger.debug("Фильтр по рейтингу >= %s", threshold)
        return [c for c in contacts if float(c.get("rating", 0)) >= threshold]

    return filter_rating


def make_sorter(field="name", reverse=False):
    """Возвращает функцию сортировки по полю."""
    def sort_contacts(contacts):
        logger.debug("Сортировка по %s", field)
        return sorted(contacts, key=lambda c: str(c.get(field, "")).lower(), reverse=reverse)

    return sort_contacts


def make_normalizer():
    """Возвращает функцию нормализации одного/списка контактов."""
    def normalize_one(contact):
        item = dict(contact)
        item["name"] = str(item.get("name", "")).strip()
        item["email"] = str(item.get("email", "")).strip().lower()
        item["group"] = str(item.get("group", "general")).strip().lower()
        item["rating"] = float(item.get("rating", 0))
        item["active"] = bool(item.get("active", True))
        return item

    def normalize_list(contacts):
        logger.debug("Нормализация %d контактов", len(contacts))
        return [normalize_one(c) for c in contacts]

    return normalize_list