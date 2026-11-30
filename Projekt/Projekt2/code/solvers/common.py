"""Minimalny format wyniku zwracanego przez funkcję solvera."""

from dataclasses import dataclass, field
from typing import Literal

import numpy as np

SolverStatus = Literal[
    "converged", "max_iter", "stagnated", "diverged", "breakdown"
]


@dataclass
class SolverResult:
    """Wynik solvera, niezależny od użytej biblioteki.

    x zawiera N przybliżonych niewiadomych, także po nieudanym przebiegu.
    status opisuje przyczynę zakończenia, a kod uruchamiający osobno sprawdza
    końcowe residuum. iterations jest liczbą wykonanych pełnych iteracji
    albo None dla LU. history zawiera pary (numer iteracji, bezwzględna
    norma 2 rzeczywistego residuum b - A @ x). Pusta lista oznacza brak
    zebranej historii. Znaczenie statusów opisano w README.md.
    """

    x: np.ndarray
    status: SolverStatus
    iterations: int | None = None
    history: list[tuple[int, float]] = field(default_factory=list)
