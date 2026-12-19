"""Точка входа CLI для управления контактами."""

import argparse
import sys
from pathlib import Path

from src.contact_manager import run_workflow, setup_logging


def create_parser():
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(description="Contact Manager CLI")
    parser.add_argument("--input", "-i", required=True, type=Path, help="Входной JSON")
    parser.add_argument("--output", "-o", required=True, type=Path, help="Выходной JSON")
    parser.add_argument(
        "--mode", "-m", required=True,
        choices=["process", "analyze", "stats"],
        help="Режим работы",
    )
    parser.add_argument("--verbose", "-v", action="store_true", help="Подробный лог DEBUG")
    parser.add_argument("--group", help="Фильтр по группе")
    parser.add_argument("--min-rating", type=float, help="Минимальный рейтинг")
    parser.add_argument(
        "--sort-by",
        choices=["name", "company", "group", "rating", "id"],
        help="Поле сортировки",
    )
    return parser


def main():
    """Запускает CLI и возвращает код выхода."""
    parser = create_parser()
    args = parser.parse_args()
    log_file = Path(__file__).parent / "data" / "app.log"
    logger = setup_logging(log_file=log_file, verbose=args.verbose)

    try:
        run_workflow(
            mode=args.mode,
            input_path=args.input,
            output_path=args.output,
            group=args.group,
            min_rating=args.min_rating,
            sort_by=args.sort_by,
        )
        return 0
    except FileNotFoundError as exc:
        logger.error("Ошибка файла: %s", exc)
        sys.stderr.write(f"Ошибка файла: {exc}\n")
        return 1
    except (ValueError, TypeError) as exc:
        logger.error("Ошибка данных: %s", exc)
        sys.stderr.write(f"Ошибка данных: {exc}\n")
        return 2
    except Exception as exc:
        logger.exception("Неожиданная ошибка")
        sys.stderr.write(f"Неожиданная ошибка: {exc}\n")
        return 3


if __name__ == "__main__":
    sys.exit(main())