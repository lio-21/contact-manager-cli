"""Настройка логирования: консоль и файл."""

import logging
from pathlib import Path


def setup_logging(log_file="data/app.log", verbose=False):
    """Создаёт и настраивает логгер пакета."""
    logger = logging.getLogger("contact_manager")
    logger.setLevel(logging.DEBUG)

    # Убираем старые обработчики, чтобы не дублировать логи
    logger.handlers.clear()

    fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

    # Консоль
    console = logging.StreamHandler()
    console.setLevel(logging.DEBUG if verbose else logging.INFO)
    console.setFormatter(fmt)
    logger.addHandler(console)

    # Файл (режим 'a' — дописывание)
    Path(log_file).parent.mkdir(parents=True, exist_ok=True)
    file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(fmt)
    logger.addHandler(file_handler)

    return logger