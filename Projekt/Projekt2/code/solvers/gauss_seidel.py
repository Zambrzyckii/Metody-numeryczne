"""Miejsce na rozwiązanie układu metodą Gaussa–Seidla."""

import numpy as np
from scipy.sparse import sparray, spmatrix, tril, triu
from scipy.sparse.linalg import SuperLU, splu

from .common import SolverResult
from .jacobi import run_stationary


def _factorize_lower(lower: spmatrix) -> SuperLU:
    """Natural-order LU of L = D - E, an exact forward substitution.

    With no column permutation and no pivoting (diag_pivot_thresh=0)
    SuperLU returns the unit lower factor L D^-1 and the diagonal factor D,
    which multiply to L, so lu.solve(rhs) is plain forward substitution. It is
    built once per call, unlike spsolve_triangular, which copies and
    rescales L on every call.
    """
    return splu(lower.tocsc(), permc_spec="NATURAL", diag_pivot_thresh=0)


def _gauss_seidel_sweep(
    x: np.ndarray, factor: SuperLU, upper: spmatrix, b: np.ndarray
) -> np.ndarray:
    """Forward sweep (D - E) x_new = F x + b, so x_new = L^-1 (b - U x)."""
    return factor.solve(b - upper @ x).astype(b.dtype, copy=False)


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
    diagonal = A.diagonal()
    # A zero diagonal makes L singular, so it is caught before splu.
    breakdown = bool(
        np.any(diagonal == 0) or not np.all(np.isfinite(diagonal))
    )
    # A = D - E - F, L = D - E (with the diagonal) and U = -F. Built once.
    upper = triu(A, 1, format="csr")
    factor = None if breakdown else _factorize_lower(tril(A, format="csr"))
    return run_stationary(
        A,
        b,
        lambda x, r: _gauss_seidel_sweep(x, factor, upper, b),
        rtol=rtol,
        atol=atol,
        maxiter=maxiter,
        x0=x0,
        record_history=record_history,
        breakdown=breakdown,
    )
