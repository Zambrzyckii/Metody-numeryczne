"""Miejsce na rozwiązanie układu metodą Jacobiego."""

from collections.abc import Callable

import numpy as np
from scipy.linalg.blas import dnrm2
from scipy.sparse import sparray, spmatrix

from .common import SolverResult

# Diverged when ||r||_2 > DIVERGENCE_FACTOR * max(||b||_2, 1). A residual
# 1e8 times the data scale is no longer a transient. In float64 it is about
# 300 orders of magnitude below overflow (1.8e308), in float32 about 30
# (3.4e38), so the solver returns before any value becomes non-finite.
DIVERGENCE_FACTOR = 1e8

# Stagnation is tested at the end of each block of STAGNATION_WINDOW
# iterations. The block is stagnated when its best residual norm is above
# (1 - STAGNATION_MARGIN) times the best norm before it.
# The block test fires only if the best norm contracts by less than 1e-3
# over 1000 iterations, that is a rate rho > 1 - 1e-6 per iteration in the
# linear phase. Such a rate needs about 1.8e7 iterations to reach 1e-8,
# far beyond the limit of 50 000, so it cannot fire on slow monotone
# convergence. It does fire on a round-off plateau, where the best norm
# stops moving.
STAGNATION_WINDOW = 1000
STAGNATION_MARGIN = 1e-3


def run_stationary(
    A: spmatrix | sparray,
    b: np.ndarray,
    step: Callable[[np.ndarray, np.ndarray], np.ndarray],
    *,
    rtol: float,
    atol: float,
    maxiter: int,
    x0: np.ndarray | None,
    record_history: bool,
    breakdown: bool = False,
) -> SolverResult:
    """Shared Jacobi and Gauss-Seidel loop, Projekt_2.pdf p. 3, eq. (2).

    step(x, r) returns the next iterate for r = b - A @ x, the residual
    tested in the same pass. The returned x is always the one whose residual
    was tested last. With breakdown=True the method cannot take a step, for
    example because of a zero on the diagonal.
    """
    b_norm = float(dnrm2(b))
    threshold = max(atol, rtol * b_norm)
    divergence_limit = DIVERGENCE_FACTOR * max(b_norm, 1.0)
    x = np.zeros_like(b) if x0 is None else np.array(x0, dtype=b.dtype)
    x_previous = x
    history: list[tuple[int, float]] = []
    best_before = np.inf  # best norm before the current stagnation block
    best_block = np.inf  # best norm inside the current block
    j = 0
    with np.errstate(over="ignore", invalid="ignore"):
        while True:
            r = b - A @ x
            norm = float(dnrm2(r))
            if not np.isfinite(norm):
                # x^(j) is not finite, so the last finite x^(j-1) is returned.
                return SolverResult(
                    x_previous, "diverged", max(j - 1, 0), history
                )
            if record_history:
                history.append((j, norm))
            if norm <= threshold:
                return SolverResult(x, "converged", j, history)
            if norm > divergence_limit:
                return SolverResult(x, "diverged", j, history)
            if j == 0:
                best_before = norm
            else:
                best_block = min(best_block, norm)
                if j % STAGNATION_WINDOW == 0:
                    if best_block > (1.0 - STAGNATION_MARGIN) * best_before:
                        return SolverResult(x, "stagnated", j, history)
                    best_before = min(best_before, best_block)
                    best_block = np.inf
            if j >= maxiter:
                return SolverResult(x, "max_iter", j, history)
            if breakdown:
                return SolverResult(x, "breakdown", j, history)
            x_previous = x
            x = step(x, r)
            j += 1


def _jacobi_update(
    x: np.ndarray, r: np.ndarray, dinv: np.ndarray
) -> np.ndarray:
    """Jacobi step x + r / diag(A) with r = b - A @ x.

    Equal to the componentwise x_i = (b_i - sum_{l != i} a_il x_l) / a_ii,
    because x_i + (b_i - sum_l a_il x_l) / a_ii has the term l = i
    cancelling x_i. One sparse product per iteration, and the residual of
    the stop test is a by-product.
    """
    return x + dinv * r


def solve_jacobi(
    A: spmatrix | sparray,
    b: np.ndarray,
    *,
    rtol: float = 1e-8,
    atol: float = 1e-12,
    maxiter: int = 20_000,
    x0: np.ndarray | None = None,
    record_history: bool = False,
) -> SolverResult:
    """Rozwiązanie Ax=b metodą Jacobiego.

    Możesz użyć biblioteki. Zachowaj precyzję przekazanych A i b.
    Zwróć ostatnie x, przyczynę zakończenia i liczbę pełnych iteracji.
    Gdy record_history=True, zapisz historię zgodnie z README.md.
    Końcowe residuum i czas wywołania sprawdza kod uruchamiający.
    """
    diagonal = A.diagonal()
    # A zero or non-finite diagonal entry makes 1 / a_ii undefined.
    breakdown = bool(
        np.any(diagonal == 0) or not np.all(np.isfinite(diagonal))
    )
    dinv = np.zeros_like(b) if breakdown else (1.0 / diagonal).astype(b.dtype)
    return run_stationary(
        A,
        b,
        lambda x, r: _jacobi_update(x, r, dinv),
        rtol=rtol,
        atol=atol,
        maxiter=maxiter,
        x0=x0,
        record_history=record_history,
        breakdown=breakdown,
    )
