"""Wczytanie danych, które opisują problem elektromagnetyczny."""

from __future__ import annotations

from dataclasses import dataclass
from os import PathLike
from typing import Any

import numpy as np
from scipy.sparse import csc_matrix

from .read_EM_data import _read_npz


@dataclass
class ElectromagneticSystem:
    """
    Oryginalne A, b i pochodzenie danych. Brak siatki, temperatur i mapowania
    FEM.
    """

    A: csc_matrix
    b: np.ndarray
    metadata: dict[str, Any]


def load_problem(
    path: str | PathLike[str] | None = None,
) -> ElectromagneticSystem:
    """Wczytuje gotowy układ Ax=b, zachowując format CSC i typ liczbowy źródła.

    Domyślny zbiór 001 zawiera rzeczywiste A i b w float64. Inny plik może
    zawierać inną precyzję lub liczby zespolone, których ta funkcja nie
    konwertuje.
    Zgodność wybranego solvera z typem danych sprawdza kod wywołujący.
    """
    A, b, provenance = _read_npz(path)
    metadata = {
        **provenance,
        "problem_type": "electromagnetic",
        "n": A.shape[0],
        "N": A.shape[0],
        "nnz": A.nnz,
        "input_format": "npz",
        "matrix_format": "csc",
        "matrix_dtype": str(A.dtype),
        "rhs_dtype": str(b.dtype),
        "has_geometry": False,
    }
    return ElectromagneticSystem(A, b, metadata)
