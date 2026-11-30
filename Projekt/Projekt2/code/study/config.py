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

OUT_DIR = CODE_ROOT / "out"
