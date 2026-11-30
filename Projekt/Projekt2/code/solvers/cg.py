"""Conjugate Gradient through scipy.sparse.linalg.cg (experiment, 6.1)."""

import numpy as np
from scipy.linalg.blas import dnrm2
from scipy.sparse import sparray, spmatrix
from scipy.sparse.linalg import cg

from .common import SolverResult


def solve_cg(
    A: spmatrix | sparray,
    b: np.ndarray,
    *,
    rtol: float = 1e-8,
    atol: float = 1e-12,
    maxiter: int = 20_000,
    x0: np.ndarray | None = None,
    record_history: bool = False,
) -> SolverResult:
    """Ax=b with unpreconditioned CG, Saad (2003), Algorithm 6.18.

    A thin wrapper over scipy.sparse.linalg.cg. The tolerances, the limit and
    x0 are always passed explicitly, never the SciPy defaults. The installed
    SciPy (1.18.1) tests the recursively updated residual with a strict < at
    the start of each iteration, returns info 0 or maxiter only, and keeps
    the dtype of A and b. The callback runs after every update, so its call
    count is the number of iterations. With record_history it also stores
    ||b - A x_j||_2 of the true residual, preceded by the entry j = 0.
    """
    threshold = max(atol, rtol * float(dnrm2(b)))
    history: list[tuple[int, float]] = []
    count = 0
    if record_history:
        start = np.zeros_like(b) if x0 is None else x0
        history.append((0, float(dnrm2(b - A @ start))))

    def callback(xk: np.ndarray) -> None:
        # xk is the live vector, updated in place, so only a norm is kept.
        nonlocal count
        count += 1
        if record_history:
            norm = float(dnrm2(b - A @ xk))
            if np.isfinite(norm):
                history.append((count, norm))

    x, info = cg(
        A, b, x0, rtol=rtol, atol=atol, maxiter=maxiter, callback=callback
    )
    x = np.array(x, dtype=b.dtype)  # a copy, SciPy may return b itself
    if record_history and count == 0:
        # No iteration ran (x0 accepted, b = 0 or maxiter = 0), so entry 0
        # must describe the returned vector.
        history = [(0, float(dnrm2(b - A @ x)))]
    if not np.all(np.isfinite(x)):
        return SolverResult(x, "breakdown", count, history)
    if maxiter == 0:
        # SciPy reports info = maxiter = 0, which would read as success.
        converged = float(dnrm2(b - A @ x)) <= threshold
        return SolverResult(
            x, "converged" if converged else "max_iter", 0, history
        )
    if info == 0:
        return SolverResult(x, "converged", count, history)
    # info > 0: the limit was reached. Other values do not occur in SciPy
    # 1.18.1 and are treated as a numerical failure.
    status = "max_iter" if info > 0 else "breakdown"
    return SolverResult(x, status, count, history)
