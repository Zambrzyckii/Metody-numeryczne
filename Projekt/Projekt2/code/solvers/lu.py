"""Miejsce na rozwiązanie układu metodą LU."""

import numpy as np
from scipy.sparse import sparray, spmatrix
from scipy.sparse.linalg import splu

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
    # splu sorts and sums the indices of its input in place, so it gets a
    # CSC copy. The library defaults are kept (SuperLU, COLAMD ordering).
    try:
        x = splu(A.tocsc(copy=True)).solve(b).astype(b.dtype, copy=False)
    except RuntimeError:
        return SolverResult(x=np.zeros_like(b), status="breakdown")
    if not np.all(np.isfinite(x)):
        return SolverResult(x=np.zeros_like(b), status="breakdown")
    return SolverResult(x=x, status="converged")
