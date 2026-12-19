"""Тесты конвейера, декораторов и CLI-ошибок."""

import json

import pytest

from src.contact_manager.decorators import count_calls, log_calls, measure_time
from src.contact_manager.pipeline import ContactPipeline, load_contacts, run_workflow

SAMPLE = [{"name": "A", "group": "work", "rating": 4.0, "email": "A@MAIL.COM"}]


def test_pipeline_run():
    """Шаги применяются по порядку."""
    p = ContactPipeline.from_steps(lambda x: x[:1])
    assert len(p.run(SAMPLE)) == 1
    assert len(p) == 1
    assert "шагов=1" in str(p)


def test_pipeline_bad_step():
    """Не-функция вызывает TypeError."""
    with pytest.raises(TypeError):
        ContactPipeline().add_step("abc")


def test_decorators():
    """Декораторы работают и сохраняют имя функции."""
    @count_calls
    @log_calls
    @measure_time
    def double(x):
        """Удвоение."""
        return x * 2

    assert double(3) == 6
    assert double.call_count == 1
    assert double.last_time >= 0
    assert double.__name__ == "double"


def test_missing_file(tmp_path):
    """Несуществующий файл -> FileNotFoundError."""
    with pytest.raises(FileNotFoundError):
        load_contacts(tmp_path / "none.json")


def test_bad_json(tmp_path):
    """Битый JSON -> ValueError."""
    bad = tmp_path / "bad.json"
    bad.write_text("{bad", encoding="utf-8")
    with pytest.raises(ValueError):
        load_contacts(bad)


def test_workflow_process(tmp_path):
    """Режим process сохраняет результат."""
    inp = tmp_path / "in.json"
    out = tmp_path / "out.json"
    inp.write_text(json.dumps(SAMPLE), encoding="utf-8")
    res = run_workflow("process", inp, out, group="work", min_rating=4.0)
    assert len(res) == 1
    assert out.exists()


def test_workflow_stats(tmp_path):
    """Режим stats возвращает словарь с summary."""
    inp = tmp_path / "in.json"
    out = tmp_path / "out.json"
    inp.write_text(json.dumps(SAMPLE), encoding="utf-8")
    res = run_workflow("stats", inp, out)
    assert "summary" in res and "top_companies" in res