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

# Structures of the comparison A (Projekt_2.pdf p. 3, "Porównanie dwóch
# wariantów"). The own variant changes only beam_insulation_width.
STRUCTURE_START = "bridge_1_start"
STRUCTURE_OWN = "bridge_1_own"

# target_nodes of the meshes A to D, a hint only. The real N is reported.
MESH_TARGETS = (525, 960, 1880, 3800)
# Mesh of the temperature maps A1 and A2.
MAP_TARGET = 1880

# Timing (Projekt_2.pdf p. 4, sec. 5.3). One discarded warm-up call, then
# this many repeats and the median. A run whose warm-up is not successful is
# repeated once only.
REPEATS = 5
REPEATS_LARGEST = 3
REPEATS_FAILED = 1
# Largest relative gap between t_total,LU of the split timing and of the
# solve_system timing that is accepted without a closer look.
LU_RATIO_RANGE = (0.75, 1.25)
# Relative tolerance of the history run against the checked residual norm.
HISTORY_TOLERANCE = 1e-12

OUT_DIR = CODE_ROOT / "out"
