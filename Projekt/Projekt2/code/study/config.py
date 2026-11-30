"""Constants of the study. Every path resolves against CODE_ROOT."""

from pathlib import Path

# Divergence and stagnation criteria live with the solvers, see
# solvers/jacobi.py, and are re-exported here for the study scripts.
from solvers.jacobi import (  # noqa: F401
    DIVERGENCE_FACTOR,
    STAGNATION_MARGIN,
    STAGNATION_WINDOW,
)

CODE_ROOT = Path(__file__).resolve().parent.parent

# Stopping rule ||b - A x||_2 <= max(ATOL, RTOL ||b||_2), Projekt_2.pdf p. 3.
RTOL = 1e-8
ATOL = 1e-12

# Same as iteration_limit in simulate.py. The solver stubs default to 20 000.
MAXITER = 50_000
