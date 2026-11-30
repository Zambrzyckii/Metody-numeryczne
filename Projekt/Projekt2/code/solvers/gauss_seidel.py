"""Miejsce na rozwiązanie układu metodą Gaussa–Seidla."""

import numpy as np
from scipy.sparse import sparray, spmatrix

from .common import SolverResult


def solve_gauss_seidel(
    A: spmatrix | sparray,
    b: np.ndarray,
    *,
    rtol: float = 1e-8,
    atol: float = 1e-12,
    maxiter: int = 20_000,
    x0: np.ndarray | None = None,
    record_history: bool = False,
) -> SolverResult:
    """Rozwiązanie Ax=b metodą Gaussa–Seidla.

    Możesz użyć biblioteki. Zachowaj precyzję przekazanych A i b.
    Zwróć ostatnie x, przyczynę zakończenia i liczbę pełnych iteracji.
    Gdy record_history=True, zapisz historię zgodnie z README.md.
    Końcowe residuum i czas wywołania sprawdza kod uruchamiający.
    """
    raise NotImplementedError(
        "Uzupełnij funkcję solve_gauss_seidel w solvers/gauss_seidel.py."
    )
