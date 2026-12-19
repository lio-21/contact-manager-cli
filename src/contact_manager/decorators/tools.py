"""Декораторы: логирование, счётчик вызовов, замер времени."""

import functools
import logging
import time

logger = logging.getLogger("contact_manager")


def log_calls(func):
    """Логирует вызов функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug("Вызов %s", func.__name__)
        result = func(*args, **kwargs)
        logger.debug("Завершена %s", func.__name__)
        return result
    return wrapper


def count_calls(func):
    """Считает количество вызовов в wrapper.call_count."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


def measure_time(func):
    """Новый декоратор: замеряет время работы в wrapper.last_time."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        wrapper.last_time = time.perf_counter() - start
        logger.debug("%s: %.6f сек", func.__name__, wrapper.last_time)
        return result
    wrapper.last_time = 0.0
    return wrapper