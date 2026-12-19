"""Тесты фабрик-замыканий."""

from src.contact_manager.factories import (
    make_group_filter,
    make_normalizer,
    make_rating_filter,
    make_sorter,
)

DATA = [
    {"name": "Anna", "group": "Work", "rating": 4.8, "email": " A@MAIL.COM "},
    {"name": "Ivan", "group": "friends", "rating": 3.5, "email": "i@mail.com"},
]


def test_group_filter():
    """Фильтр по группе без учёта регистра."""
    res = make_group_filter(" work ")(DATA)
    assert len(res) == 1 and res[0]["name"] == "Anna"


def test_rating_filter():
    """Фильтр по рейтингу."""
    res = make_rating_filter(4.0)(DATA)
    assert len(res) == 1


def test_sorter():
    """Сортировка по имени."""
    res = make_sorter("name")(DATA)
    assert res[0]["name"] == "Anna"


def test_normalizer():
    """Нормализация email и группы."""
    res = make_normalizer()(DATA)
    assert res[0]["email"] == "a@mail.com"
    assert res[0]["group"] == "work"


def test_empty_input_factories():
    """Граничный случай: пустой список."""
    assert make_group_filter("work")([]) == []