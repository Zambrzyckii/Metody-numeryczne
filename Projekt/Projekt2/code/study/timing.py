"""Time measurement, Projekt_2.pdf p. 4, sec. 5.3 (docs 4.3, 4.4)."""

from __future__ import annotations

import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from statistics import median
from time import perf_counter
from typing import Callable

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np  # noqa: E402
from scipy.linalg.blas import dnrm2  # noqa: E402
from scipy.sparse import sparray, spmatrix  # noqa: E402
from scipy.sparse.linalg import splu  # noqa: E402

from config import REPEATS_FAILED  # noqa: E402
from postprocessing.solution import solve_system  # noqa: E402
from solvers import SolverResult  # noqa: E402


@dataclass
class Timing:
    """Median time of one method on one system and its checked result."""

    status: str
    iterations: int | None
    repeats: int
    times: list[float]
    time_total: float
    residual_norm: float
    relative_residual: float | None
    threshold: float
    residual_passed: bool
    successful: bool
    warmup_successful: bool
    iterations_repeatable: bool

    def as_dict(self) -> dict:
        return asdict(self)


@dataclass
class LuTiming(Timing):
    """Timing of LU split into setup and solve (sec. 5.3)."""

    setup_times: list[float]
    solve_times: list[float]
    time_setup: float
    time_solve: float
    time_median_of_sums: float


def _residual(
    A: spmatrix | sparray,
    b: np.ndarray,
    x: np.ndarray,
    rtol: float,
    atol: float,
) -> tuple[float, float | None, float, bool]:
    """Norm, relative norm, threshold and pass of b - A x, original float64."""
    rhs_norm = float(dnrm2(b))
    threshold = max(atol, rtol * rhs_norm)
    with np.errstate(over="ignore", invalid="ignore"):
        residual = b - A @ x.astype(np.float64)
    norm = float(dnrm2(residual)) if np.all(np.isfinite(residual)) else np.inf
    relative = norm / rhs_norm if rhs_norm else None
    passed = bool(np.isfinite(norm) and norm <= threshold)
    return norm, relative, threshold, passed


def time_solver(
    A: spmatrix | sparray,
    b: np.ndarray,
    solver: Callable[..., SolverResult],
    *,
    repeats: int,
    rtol: float,
    atol: float,
    maxiter: int,
) -> Timing:
    """Warm-up, then median of solve_system calls, history off (sec. 5.3)."""
    kwargs = {"rtol": rtol, "atol": atol, "maxiter": maxiter}
    warmup = solve_system(A, b, solver, record_history=False, **kwargs)
    count = repeats if warmup.successful else REPEATS_FAILED
    runs = [
        solve_system(A, b, solver, record_history=False, **kwargs)
        for _ in range(count)
    ]
    last = runs[-1]
    times = [run.elapsed_seconds for run in runs]
    return Timing(
        status=last.result.status,
        iterations=last.result.iterations,
        repeats=count,
        times=times,
        time_total=float(median(times)),
        residual_norm=last.residual_norm,
        relative_residual=last.relative_residual,
        threshold=last.threshold,
        residual_passed=last.residual_passed,
        successful=last.successful,
        warmup_successful=warmup.successful,
        iterations_repeatable=len(
            {run.result.iterations for run in runs + [warmup]}
        ) == 1,
    )


def _lu_once(
    A: spmatrix | sparray, b: np.ndarray
) -> tuple[np.ndarray | None, float, float]:
    """Setup (CSC copy and splu, as in solvers/lu.py) and solve, timed."""
    started = perf_counter()
    try:
        factor = splu(A.tocsc(copy=True))
    except RuntimeError:
        return None, perf_counter() - started, 0.0
    middle = perf_counter()
    x = factor.solve(b)
    return x, middle - started, perf_counter() - middle


def time_lu_split(
    A: spmatrix | sparray,
    b: np.ndarray,
    *,
    repeats: int,
    rtol: float,
    atol: float,
) -> LuTiming:
    """t_setup, t_solve and t_total,LU, each repeat factorizes again.

    t_total,LU = median(t_setup) + median(t_solve), docs 4.3. The median of
    the per-repeat sums is stored too. This function bypasses solve_system, so
    it recomputes the final residual itself from the original A, b and x.
    """
    x, _, _ = _lu_once(A, b)  # discarded warm-up
    warmup_ok = x is not None and bool(np.all(np.isfinite(x)))
    count = repeats if warmup_ok else REPEATS_FAILED
    setup_times, solve_times = [], []
    for _ in range(count):
        x, setup, solve = _lu_once(A, b)
        setup_times.append(setup)
        solve_times.append(solve)
    ok = x is not None and bool(np.all(np.isfinite(x)))
    if ok:
        norm, relative, threshold, passed = _residual(A, b, x, rtol, atol)
    else:
        rhs_norm = float(dnrm2(b))
        norm, relative, threshold, passed = (
            np.inf,
            None,
            max(atol, rtol * rhs_norm),
            False,
        )
    totals = [s + t for s, t in zip(setup_times, solve_times)]
    time_setup = float(median(setup_times))
    time_solve = float(median(solve_times))
    return LuTiming(
        status="converged" if ok else "breakdown",
        iterations=None,
        repeats=count,
        times=totals,
        time_total=time_setup + time_solve,
        residual_norm=norm,
        relative_residual=relative,
        threshold=threshold,
        residual_passed=passed,
        successful=ok and passed,
        warmup_successful=warmup_ok,
        iterations_repeatable=True,
        setup_times=setup_times,
        solve_times=solve_times,
        time_setup=time_setup,
        time_solve=time_solve,
        time_median_of_sums=float(median(totals)),
    )
