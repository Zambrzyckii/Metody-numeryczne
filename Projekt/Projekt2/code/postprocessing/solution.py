"""Wywołanie solvera i niezależna kontrola oryginalnego układu równań."""

from __future__ import annotations

from dataclasses import dataclass
from numbers import Real
from time import perf_counter
from typing import Callable

import numpy as np
from scipy import sparse
from scipy.linalg.blas import dnrm2

from solvers import SolverResult


@dataclass
class CheckedSolution:
    """Status solvera i kontrola residuum są osobnymi informacjami."""

    result: SolverResult
    elapsed_seconds: float
    residual_norm: float
    relative_residual: float | None
    threshold: float
    residual_passed: bool
    solver_dtype: str
    record_history: bool
    rtol: float
    atol: float
    maxiter: int

    @property
    def successful(self) -> bool:
        return self.result.status == "converged" and self.residual_passed


def solve_system(
    A: sparse.spmatrix,
    b: np.ndarray,
    solver: Callable[..., SolverResult],
    *,
    solver_dtype: str = "float64",
    rtol: float = 1e-8,
    atol: float = 1e-12,
    maxiter: int = 50000,
    record_history: bool = False,
) -> CheckedSolution:
    """Kopiuje A w CSR/CSC i b przed pomiarem, sprawdza x po pomiarze.

    Timer obejmuje całe wywołanie funkcji solvera, w tym przygotowanie metody
    i faktoryzację LU. Dla pomiarów B1 wyłącz record_history. Historię do D1
    zbierz osobnym wywołaniem z tym samym A,b. Nie zmieniamy statusu solvera
    na podstawie końcowego residuum, aby nie ukryć rozbieżnych komunikatów.
    Dokładność oceniamy kryterium residuum oryginalnych A,b w float64.
    Kontrola nie wyznacza rozwiązania referencyjnego ani błędu rozwiązania.
    """
    if solver_dtype not in ("float32", "float64"):
        raise ValueError("solver_dtype musi wynosić 'float32' albo 'float64'.")
    if (
        not sparse.issparse(A)
        or A.format not in ("csr", "csc")
        or A.dtype != np.float64
        or not isinstance(b, np.ndarray)
        or b.dtype != np.float64
    ):
        raise ValueError(
            "Oryginalne A musi mieć format CSR/CSC, a A i b muszą pozostać w"
            " float64."
        )
    if (
        A.ndim != 2
        or A.shape[0] == 0
        or A.shape[0] != A.shape[1]
        or b.shape != (A.shape[0],)
    ):
        raise ValueError(
            "Wymagane są niepusta kwadratowa macierz A i wektor b o kształcie"
            " (N,)."
        )
    if not np.all(np.isfinite(A.data)) or not np.all(np.isfinite(b)):
        raise ValueError("A i b muszą zawierać skończone wartości.")
    if any(
        not isinstance(value, Real)
        or isinstance(value, (bool, np.bool_))
        or not np.isfinite(value)
        or value < 0
        for value in (rtol, atol)
    ):
        raise ValueError("Tolerancje muszą być skończone i nieujemne.")
    if (
        isinstance(maxiter, bool)
        or not isinstance(maxiter, (int, np.integer))
        or maxiter < 0
    ):
        raise ValueError("Limit iteracji musi być nieujemną liczbą całkowitą.")
    rhs_norm = float(dnrm2(b))
    threshold = max(atol, rtol * rhs_norm)
    if not np.isfinite(rhs_norm) or not np.isfinite(threshold):
        raise ValueError(
            "Norma b albo próg zakończenia iteracji przekracza zakres float64."
        )
    # Kopie chronią oryginalny układ także wtedy, gdy solver modyfikuje
    # argumenty.
    matrix = A.copy()
    matrix.check_format(full_check=True)
    with np.errstate(over="ignore", invalid="ignore"):
        matrix = matrix.astype(solver_dtype, copy=False)
        rhs = b.astype(solver_dtype, copy=True)
    if not np.all(np.isfinite(matrix.data)) or not np.all(np.isfinite(rhs)):
        raise ValueError("Dane przekraczają zakres wybranej precyzji solvera.")

    started = perf_counter()
    result = solver(
        matrix,
        rhs,
        rtol=rtol,
        atol=atol,
        maxiter=maxiter,
        x0=None,
        record_history=record_history,
    )
    elapsed = perf_counter() - started

    if not isinstance(result, SolverResult):
        raise ValueError(
            "Solver musi zwracać SolverResult opisany w solvers/README.md."
        )
    if not isinstance(result.status, str) or result.status not in {
        "converged",
        "max_iter",
        "stagnated",
        "diverged",
        "breakdown",
    }:
        raise ValueError("Nieznany status zakończenia solvera.")
    x = np.asarray(result.x)
    if x.shape != b.shape or np.iscomplexobj(x) or x.dtype.kind != "f":
        raise ValueError(
            "Solver musi zwrócić rzeczywisty wektor x o kształcie (N,)."
        )
    if x.dtype != np.dtype(solver_dtype):
        raise ValueError(
            "Typ x różni się od solver_dtype. Sprawdź precyzję obliczeń"
            " solvera."
        )
    if result.iterations is not None and (
        isinstance(result.iterations, bool)
        or not isinstance(result.iterations, (int, np.integer))
        or result.iterations < 0
    ):
        raise ValueError(
            "Liczba iteracji musi być nieujemna albo None dla metody"
            " bezpośredniej."
        )
    previous = -1
    if not isinstance(result.history, list):
        raise ValueError(
            "Historia musi być listą par (numer iteracji, norma residuum)."
        )
    for entry in result.history:
        if not isinstance(entry, (tuple, list)) or len(entry) != 2:
            raise ValueError(
                "Każdy wpis historii musi zawierać numer iteracji i normę"
                " residuum."
            )
        iteration, norm = entry
        if (
            isinstance(iteration, bool)
            or not isinstance(iteration, (int, np.integer))
            or iteration <= previous
            or not isinstance(norm, Real)
            or isinstance(norm, (bool, np.bool_))
            or norm < 0
            or not np.isfinite(norm)
        ):
            raise ValueError(
                "Historia wymaga rosnących numerów iteracji i skończonych,"
                " nieujemnych norm."
            )
        if result.iterations is None or iteration > result.iterations:
            raise ValueError(
                "Historia nie może wykraczać poza liczbę wykonanych iteracji."
            )
        previous = iteration
    # Sprawdzenie zawsze używa oryginalnych A64,b64, również po obliczeniach
    # float32.
    with np.errstate(over="ignore", invalid="ignore"):
        residual = b - A @ x.astype(np.float64)
    absolute = (
        float(dnrm2(residual))
        if np.all(np.isfinite(residual))
        else float("inf")
    )
    relative = absolute / rhs_norm if rhs_norm else None
    passed = bool(np.isfinite(absolute) and absolute <= threshold)
    return CheckedSolution(
        result,
        elapsed,
        absolute,
        relative,
        threshold,
        passed,
        solver_dtype,
        record_history,
        float(rtol),
        float(atol),
        int(maxiter),
    )
