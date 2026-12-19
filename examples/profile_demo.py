"""Профилирование через cProfile и timeit + сравнение оптимизации."""

import cProfile
import pstats
import sys
import timeit
from pathlib import Path

sys.path.insert(0, str(Path(__file__ ).resolve().parent.parent))

from src.contact_manager import ContactAnalyzer, load_contacts
from src.contact_manager.factories import make_group_filter, make_normalizer
from src.contact_manager.pipeline import ContactPipeline


def make_big_data(n=2000):
    """Генерирует большой список контактов."""
    groups = ["work", "friends", "family", "clients"]
    return [
        {
            "id": i,
            "name": f"User {i}",
            "email": f"U{i}@MAIL.COM",
            "company": f"Comp{i % 5}",
            "group": groups[i % 4],
            "active": i % 2 == 0,
            "rating": 3.0 + (i % 20) / 10,
        }
        for i in range(n)
    ]


def main():
    """Запускает cProfile, timeit и сравнение."""
    root = Path(__file__).resolve().parent.parent
    data = load_contacts(root / "data" / "input.json") + make_big_data(2000)

    # 1. cProfile
    profiler = cProfile.Profile()
    profiler.enable()
    pipeline = ContactPipeline.from_steps(make_normalizer(), make_group_filter("work"))
    processed = pipeline.run(data)
    ContactAnalyzer(processed).summary()
    profiler.disable()
    print("=== cProfile: топ-5 функций ===")
    pstats.Stats(profiler).sort_stats("cumulative").print_stats(5)

    # 2. timeit для двух функций
    norm = make_normalizer()
    filt = make_group_filter("work")
    print("=== timeit (20 запусков) ===")
    print(f"normalizer: {timeit.timeit(lambda: norm(data), number=20):.4f} сек")
    print(f"group_filter: {timeit.timeit(lambda: filt(data), number=20):.4f} сек")

    # 3. Сравнение режимов
    print("=== Сравнение режимов ===")
    for mode in ("process", "analyze", "stats"):
        start = timeit.default_timer()
        p = ContactPipeline.from_steps(make_normalizer())
        d = p.run(data)
        a = ContactAnalyzer(d)
        if mode == "analyze":
            a.summary()
        elif mode == "stats":
            a.summary()
            a.group_counts()
            a.top_companies()
        duration = timeit.default_timer() - start
        print(f"{mode}: {duration:.4f} сек")

    # 4. Оптимизация: нормализация один раз vs повторно в фильтре
    target = "work"
    t_naive = timeit.timeit(
        lambda: [c for c in data if str(c.get("group", "")).strip().lower() == target],
        number=30,
    )
    normalized = [
        {**c, "group": str(c.get("group", "")).strip().lower()} for c in data
    ]
    t_fast = timeit.timeit(
        lambda: [c for c in normalized if c.get("group") == target],
        number=30,
    )
    print("=== Оптимизация (30 запусков) ===")
    print(f"Повторная нормализация: {t_naive:.4f} сек")
    print(f"Предварительная нормализация: {t_fast:.4f} сек")
    print(f"Ускорение: {t_naive / t_fast:.2f}x")


if __name__ == "__main__":
    main()