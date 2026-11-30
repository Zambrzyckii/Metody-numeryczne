"""Samowystarczalny dostęp do gotowych układów elektromagnetycznych Ax=b."""

from .problem import ElectromagneticSystem, load_problem
from .read_EM_data import DEFAULT_DATA_PATH, read_EM_data

__all__ = [
    "ElectromagneticSystem",
    "load_problem",
    "read_EM_data",
    "DEFAULT_DATA_PATH",
]
