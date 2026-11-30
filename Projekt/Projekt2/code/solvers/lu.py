"""Miejsce na rozwiązanie układu metodą LU."""

import numpy as np
from scipy.sparse import sparray, spmatrix

from .common import SolverResult


def solve_lu(
    A: spmatrix | sparray,
    b: np.ndarray,
    *,
    rtol: float = 1e-8,
    atol: float = 1e-12,
    maxiter: int = 20_000,
    x0: np.ndarray | None = None,
    record_history: bool = False,
) -> SolverResult:
    """Rozwiązanie Ax=b z zastosowaniem faktoryzacji LU.

    Możesz użyć biblioteki. Zachowaj precyzję przekazanych A i b.
    Zwróć SolverResult z x oraz statusem. LU nie wymaga liczby iteracji
    ani historii. Wspólne parametry wywołania opisano w README.md.
    Końcowe residuum i czas wywołania sprawdza kod uruchamiający.
    """
    raise NotImplementedError("Uzupełnij funkcję solve_lu w solvers/lu.py.")
