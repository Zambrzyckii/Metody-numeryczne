"""
Montaż P1 rozwinięty z poisson_2d_multi_holes.py, bez uruchamiania solvera.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Any

import numpy as np
from numpy.typing import NDArray
from scipy import sparse
from scipy.sparse.csgraph import connected_components

from .data import MeshData


@dataclass
class LinearSystem:
    """Układ zredukowany oraz dane potrzebne do odtworzenia pola i bilansu."""

    A: sparse.csr_matrix
    b: NDArray[np.float64]
    K: sparse.csr_matrix
    F: NDArray[np.float64]
    mesh: MeshData
    free_dofs: NDArray[np.int64]
    dirichlet_dofs: NDArray[np.int64]
    dirichlet_values: NDArray[np.float64]
    metadata: dict[str, Any]

    def restore(self, x: NDArray) -> NDArray:
        """
        Wstawia niewiadome i zadane temperatury w oryginalnej kolejności węzłów.
        """
        x = np.asarray(x)
        if x.shape != (len(self.free_dofs),) or not np.all(np.isfinite(x)):
            raise ValueError(
                "Rozwiązanie ma nieprawidłowy kształt albo niefinitywne"
                " wartości."
            )
        temperature = np.empty(
            len(self.mesh.points), dtype=np.result_type(x.dtype, np.float64)
        )
        temperature[self.free_dofs] = x
        temperature[self.dirichlet_dofs] = self.dirichlet_values
        return temperature

    @property
    def full_to_reduced(self) -> NDArray[np.int64]:
        mapping = np.full(len(self.mesh.points), -1, dtype=np.int64)
        mapping[self.free_dofs] = np.arange(len(self.free_dofs))
        return mapping


def element_geometry(mesh: MeshData) -> tuple[NDArray, NDArray]:
    """Zwraca pola [m²] i gradienty funkcji P1 [1/m], kształt (ne,3,2)."""
    points = mesh.points[mesh.triangles]
    first, second, third = points[:, 0], points[:, 1], points[:, 2]
    det = (second[:, 0] - first[:, 0]) * (third[:, 1] - first[:, 1]) - (
        third[:, 0] - first[:, 0]
    ) * (second[:, 1] - first[:, 1])
    if np.any(det <= 0) or not np.all(np.isfinite(det)):
        raise ValueError(
            "Trójkąty muszą mieć dodatnie pola i zgodną orientację CCW."
        )
    beta = np.column_stack(
        (
            second[:, 1] - third[:, 1],
            third[:, 1] - first[:, 1],
            first[:, 1] - second[:, 1],
        )
    )
    gamma = np.column_stack(
        (
            third[:, 0] - second[:, 0],
            first[:, 0] - third[:, 0],
            second[:, 0] - first[:, 0],
        )
    )
    return det / 2, np.stack((beta, gamma), axis=-1) / det[:, None, None]


def validate_mesh(mesh: MeshData) -> dict[str, float | int]:
    """Sprawdza geometrię, topologię oraz kompletność jawnych oznaczeń."""
    p, t, edges = mesh.points, mesh.triangles, mesh.boundary_edges
    if p.ndim != 2 or p.shape[1] != 2 or not np.all(np.isfinite(p)):
        raise ValueError("Punkty muszą tworzyć skończoną tablicę n×2.")
    if (
        t.ndim != 2
        or t.shape[1] != 3
        or len(t) == 0
        or not np.issubdtype(t.dtype, np.integer)
    ):
        raise ValueError("Elementy muszą być niepustą całkowitą tablicą ne×3.")
    if t.min() < 0 or t.max() >= len(p) or len(np.unique(t)) != len(p):
        raise ValueError("Niepoprawne indeksy albo nieużywane węzły siatki.")
    if len(np.unique(np.sort(t, axis=1), axis=0)) != len(t):
        raise ValueError("Siatka zawiera zduplikowane trójkąty.")
    if not np.isfinite(mesh.depth) or mesh.depth <= 0:
        raise ValueError("Długość poza płaszczyzną musi być dodatnia.")
    if mesh.region_ids.shape != (len(t),) or not np.issubdtype(
        mesh.region_ids.dtype, np.integer
    ):
        raise ValueError("Każdy trójkąt wymaga całkowitego region_id.")
    for tag in np.unique(mesh.region_ids):
        if int(tag) not in mesh.materials:
            raise ValueError(f"Brak materiału regionu {tag}.")
        if not np.isfinite(mesh.sources.get(int(tag), 0.0)):
            raise ValueError("Źródło objętościowe musi być skończone.")
    if (
        edges.ndim != 2
        or edges.shape[1] != 2
        or mesh.boundary_tags.shape != (len(edges),)
    ):
        raise ValueError("Każda krawędź brzegu wymaga dwóch węzłów i tagu.")
    if not np.issubdtype(mesh.boundary_tags.dtype, np.integer):
        raise ValueError("Oznaczenia brzegów muszą być całkowite.")
    if (
        not np.issubdtype(edges.dtype, np.integer)
        or edges.size == 0
        or edges.min() < 0
        or edges.max() >= len(p)
    ):
        raise ValueError("Niepoprawne indeksy krawędzi brzegowych.")
    all_edges = np.sort(
        np.vstack((t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]])), axis=1
    )
    unique, count = np.unique(all_edges, axis=0, return_counts=True)
    if np.any(count > 2):
        raise ValueError("Krawędź należy do więcej niż dwóch trójkątów.")
    supplied = np.sort(edges, axis=1)
    if len(np.unique(supplied, axis=0)) != len(supplied):
        raise ValueError("Krawędź brzegowa ma powielone oznaczenie.")
    supplied = supplied[np.lexsort((supplied[:, 1], supplied[:, 0]))]
    if not np.array_equal(supplied, unique[count == 1]):
        raise ValueError(
            "Oznaczone krawędzie nie pokrywają dokładnie zewnętrznego brzegu."
        )
    _, boundary_degree = np.unique(supplied, return_counts=True)
    if np.any(boundary_degree != 2):
        raise ValueError(
            "Brzeg musi tworzyć zamknięte pętle bez połączeń obszarów wyłącznie"
            " w punkcie."
        )
    for tag in np.unique(mesh.boundary_tags):
        if (
            int(tag) not in mesh.boundaries
            or int(tag) not in mesh.boundary_names
        ):
            raise ValueError(f"Brak warunku albo nazwy brzegu {tag}.")
    areas, _ = element_geometry(mesh)
    coordinates = p[t]
    lengths = np.linalg.norm(coordinates[:, [1, 2, 0]] - coordinates, axis=2)
    cosines = (
        lengths**2
        + np.roll(lengths, 1, axis=1) ** 2
        - np.roll(lengths, -1, axis=1) ** 2
    ) / (2 * lengths * np.roll(lengths, 1, axis=1))
    angles = np.degrees(np.arccos(np.clip(cosines, -1, 1)))
    return {
        "nodes": len(p),
        "elements": len(t),
        "min_area": float(areas.min()),
        "min_angle_degrees": float(angles.min()),
        "area": float(areas.sum()),
    }


def _dirichlet_data(mesh: MeshData) -> tuple[NDArray, NDArray]:
    values: dict[int, float] = {}
    for tag, condition in mesh.boundaries.items():
        if condition.kind != "dirichlet":
            continue
        for node in np.unique(mesh.boundary_edges[mesh.boundary_tags == tag]):
            index = int(node)
            if index in values and not np.isclose(
                values[index], condition.value, atol=1e-12, rtol=0
            ):
                raise ValueError(
                    f"Sprzeczne temperatury Dirichleta w węźle {node}."
                )
            values[index] = condition.value
    indices = np.array(sorted(values), dtype=np.int64)
    return indices, np.array(
        [values[int(i)] for i in indices], dtype=np.float64
    )


def _check_anchors(mesh: MeshData, fixed: NDArray) -> None:
    triangles = mesh.triangles
    row = triangles[:, [0, 1, 2]].ravel()
    col = triangles[:, [1, 2, 0]].ravel()
    graph = sparse.coo_matrix(
        (np.ones(len(row)), (row, col)), shape=(len(mesh.points),) * 2
    )
    components, labels = connected_components(graph, directed=False)
    anchors = set(labels[fixed].tolist())
    for tag, bc in mesh.boundaries.items():
        if bc.kind == "robin" and bc.coefficient > 0:
            anchors.update(
                labels[
                    mesh.boundary_edges[mesh.boundary_tags == tag].ravel()
                ].tolist()
            )
    if len(anchors) != components:
        raise ValueError(
            "Każda spójna część wymaga Dirichleta lub Robina z h>0. Czysty"
            " Neumann jest osobliwy."
        )


def assemble_load(mesh: MeshData, areas: NDArray | None = None) -> NDArray:
    """Montaż prawej strony F, niezależny od montażu macierzy."""
    if areas is None:
        areas, _ = element_geometry(mesh)
    values = np.array(
        [mesh.sources.get(int(tag), 0.0) for tag in mesh.region_ids]
    )
    load = np.zeros(len(mesh.points), dtype=np.float64)
    np.add.at(
        load,
        mesh.triangles.ravel(),
        np.repeat(mesh.depth * areas * values / 3, 3),
    )
    for tag, bc in mesh.boundaries.items():
        edges = mesh.boundary_edges[mesh.boundary_tags == tag]
        if len(edges) == 0 or bc.kind == "dirichlet":
            continue
        lengths = np.linalg.norm(
            mesh.points[edges[:, 1]] - mesh.points[edges[:, 0]], axis=1
        )
        value = bc.coefficient * bc.ambient if bc.kind == "robin" else -bc.value
        np.add.at(
            load, edges.ravel(), np.repeat(mesh.depth * lengths * value / 2, 2)
        )
    return load


def assemble(mesh: MeshData) -> LinearSystem:
    """
    Buduje K,F i A=K_ff, b=F_f-K_fd T_d. Wszystkie obliczenia FEM są float64.
    """
    quality = validate_mesh(mesh)
    fixed, values = _dirichlet_data(mesh)
    _check_anchors(mesh, fixed)
    areas, gradients = element_geometry(mesh)
    conductivity = np.array(
        [mesh.materials[int(tag)].conductivity for tag in mesh.region_ids]
    )
    # Zachowana zwektoryzowana konstrukcja lokalnych P1 i montaż COO -> CSR z
    # kodu 005.
    local = (
        mesh.depth
        * conductivity[:, None, None]
        * areas[:, None, None]
        * np.einsum("eik,ejk->eij", gradients, gradients)
    )
    rows = [np.broadcast_to(mesh.triangles[:, :, None], local.shape).ravel()]
    cols = [np.broadcast_to(mesh.triangles[:, None, :], local.shape).ravel()]
    data = [local.ravel()]
    for tag, bc in mesh.boundaries.items():
        if bc.kind != "robin" or bc.coefficient == 0:
            continue
        edges = mesh.boundary_edges[mesh.boundary_tags == tag]
        lengths = np.linalg.norm(
            mesh.points[edges[:, 1]] - mesh.points[edges[:, 0]], axis=1
        )
        robin = (
            mesh.depth
            * bc.coefficient
            * lengths[:, None, None]
            / 6
            * np.array([[2.0, 1.0], [1.0, 2.0]])
        )
        rows.append(np.broadcast_to(edges[:, :, None], robin.shape).ravel())
        cols.append(np.broadcast_to(edges[:, None, :], robin.shape).ravel())
        data.append(robin.ravel())
    K = sparse.coo_matrix(
        (np.concatenate(data), (np.concatenate(rows), np.concatenate(cols))),
        shape=(len(mesh.points),) * 2,
    ).tocsr()
    K.sum_duplicates()
    K.eliminate_zeros()
    K.sort_indices()
    F = assemble_load(mesh, areas)
    free = np.setdiff1d(np.arange(len(mesh.points), dtype=np.int64), fixed)
    if len(free) == 0:
        raise ValueError(
            "Siatka nie zawiera niewiadomych swobodnych. Należy ją zagęścić."
        )
    A = K[free][:, free].tocsr()
    b = F[free] - K[free][:, fixed] @ values
    metadata = {
        **mesh.metadata,
        "N": len(free),
        "nnz": A.nnz,
        "matrix_unit": "W/K",
        "rhs_unit": "W",
        "field_unit": "degC",
        "mesh_quality": quality,
    }
    return LinearSystem(A, b, K, F, mesh, free, fixed, values, metadata)


def with_boundary_temperatures(
    system: LinearSystem, overrides: dict[int | str, float]
) -> LinearSystem:
    """Zmienia T_D/T_inf bez ponownego montażu K/A lub generowania siatki."""
    conditions = dict(system.mesh.boundaries)
    name_to_tag = {
        name: tag for tag, name in system.mesh.boundary_names.items()
    }
    for key, value in overrides.items():
        tag = name_to_tag.get(key) if isinstance(key, str) else key
        if tag not in conditions or not np.isfinite(value):
            raise ValueError(
                f"Nieznany brzeg lub niepoprawna temperatura: {key}."
            )
        bc = conditions[tag]
        if bc.kind == "dirichlet":
            conditions[tag] = replace(bc, value=float(value))
        elif bc.kind == "robin":
            conditions[tag] = replace(bc, ambient=float(value))
        else:
            raise ValueError(
                "Temperaturę można zmieniać tylko dla Dirichleta albo Robina."
            )
    mesh = replace(system.mesh, boundaries=conditions)
    fixed, values = _dirichlet_data(mesh)
    F = assemble_load(mesh)
    b = F[system.free_dofs] - system.K[system.free_dofs][:, fixed] @ values
    return replace(
        system,
        b=b,
        F=F,
        mesh=mesh,
        dirichlet_values=values,
        metadata={
            **system.metadata,
            "temperature_overrides": {str(k): v for k, v in overrides.items()},
        },
    )
