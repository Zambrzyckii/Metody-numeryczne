"""Jawny kontrakt danych: jednostki SI, temperatury w stopniach Celsjusza."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

import numpy as np
from numpy.typing import NDArray


@dataclass(frozen=True)
class Material:
    """Stała izotropowa przewodność cieplna w W/(m K)."""

    name: str
    conductivity: float

    def __post_init__(self) -> None:
        if (
            not isinstance(self.name, str)
            or not self.name.strip()
            or not np.isfinite(self.conductivity)
            or self.conductivity <= 0
        ):
            raise ValueError(
                "Materiał wymaga nazwy i dodatniej skończonej przewodności."
            )


@dataclass(frozen=True)
class BoundaryCondition:
    """Neumann value=q_n [W/m²] jest dodatni na zewnątrz materiału."""

    kind: Literal["dirichlet", "neumann", "robin"]
    value: float = 0.0
    coefficient: float = 0.0
    ambient: float = 0.0

    def __post_init__(self) -> None:
        if self.kind not in {"dirichlet", "neumann", "robin"}:
            raise ValueError(
                f"Nieznany rodzaj warunku brzegowego: {self.kind}."
            )
        if not np.all(
            np.isfinite([self.value, self.coefficient, self.ambient])
        ):
            raise ValueError(
                "Parametry warunku brzegowego muszą być skończone."
            )
        if self.coefficient < 0:
            raise ValueError("Współczynnik wymiany ciepła nie może być ujemny.")


@dataclass
class MeshData:
    """
    Siatka P1 z regionami, oznaczonym brzegiem i fizyką niezależną od solvera.
    """

    points: NDArray[np.float64]
    triangles: NDArray[np.int64]
    region_ids: NDArray[np.int64]
    boundary_edges: NDArray[np.int64]
    boundary_tags: NDArray[np.int64]
    materials: dict[int, Material]
    sources: dict[int, float]
    boundaries: dict[int, BoundaryCondition]
    boundary_names: dict[int, str]
    region_names: dict[int, str]
    depth: float
    metadata: dict[str, Any] = field(default_factory=dict)
