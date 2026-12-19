"""Тесты ContactAnalyzer."""

from src.contact_manager.analyzers import ContactAnalyzer

CONTACTS = [
    {"name": "A", "group": "work", "active": True, "rating": 5.0, "company": "Acme"},
    {"name": "B", "group": "work", "active": False, "rating": 3.0, "company": "Acme"},
    {"name": "C", "group": "home", "active": True, "rating": 4.0, "company": "Beta"},
]


def test_len_str_iter():
    """Магические методы."""
    a = ContactAnalyzer(CONTACTS)
    assert len(a) == 3
    assert "всего=3" in str(a)
    assert [c["name"] for c in a] == ["A", "B", "C"]


def test_call_and_summary():
    """call и summary."""
    a = ContactAnalyzer(CONTACTS)
    s = a()
    assert s["total"] == 3
    assert s["active"] == 2
    assert s["average_rating"] == 4.0
    assert a.summary.call_count >= 1


def test_classmethods():
    """Альтернативные конструкторы."""
    assert len(ContactAnalyzer.from_json_data(CONTACTS)) == 3
    assert len(ContactAnalyzer.from_single(CONTACTS[0])) == 1


def test_empty_no_zero_division():
    """Пустой список не вызывает деление на ноль."""
    s = ContactAnalyzer([]).summary()
    assert s["total"] == 0 and s["average_rating"] == 0.0


def test_group_counts_and_top_companies():
    """Статистика по группам и компаниям."""
    a = ContactAnalyzer(CONTACTS)
    assert a.group_counts() == {"work": 2, "home": 1}
    assert a.top_companies(1)[0] == ("Acme", 2)