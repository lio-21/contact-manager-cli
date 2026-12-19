"""Пакет Contact Manager."""

from .analyzers import ContactAnalyzer
from .decorators import count_calls, log_calls, measure_time
from .factories import (
    make_group_filter,
    make_normalizer,
    make_rating_filter,
    make_sorter,
)
from .logger import setup_logging
from .pipeline import ContactPipeline, load_contacts, run_workflow, save_result

version = "1.0.0"

all = [
    "ContactAnalyzer",
    "ContactPipeline",
    "version",
    "count_calls",
    "load_contacts",
    "log_calls",
    "make_group_filter",
    "make_normalizer",
    "make_rating_filter",
    "make_sorter",
    "measure_time",
    "run_workflow",
    "save_result",
    "setup_logging",
]