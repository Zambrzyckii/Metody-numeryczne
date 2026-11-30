"""Trzy puste funkcje do uzupełnienia oraz wspólny format wyniku."""

from .cg import solve_cg
from .common import SolverResult, SolverStatus
from .gauss_seidel import solve_gauss_seidel
from .jacobi import solve_jacobi
from .lu import solve_lu

__all__ = [
    "SolverResult",
    "SolverStatus",
    "solve_lu",
    "solve_jacobi",
    "solve_gauss_seidel",
    "solve_cg",
]
