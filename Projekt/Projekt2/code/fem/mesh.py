"""Siatki Gmsh P1 dopasowane do krzywych i współdzielonych interfejsów
materiałów.

Klasyfikacja brzegu odbywa się na krzywych CAD przed generowaniem elementów.
Nie odtwarzamy warunków brzegowych przez położenie węzłów względem prostokąta.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from contextlib import contextmanager
from copy import deepcopy
from math import ceil, pi, sqrt
from threading import RLock
from typing import Any
from uuid import uuid4

import numpy as np

from .data import MeshData
from .geometry import Circle, GeometrySpec

_GMSH_LOCK = RLock()

_GMSH_OPTIONS = {
    "General.Terminal": 0,
    "General.NumThreads": 1,
    "Mesh.Algorithm": 6,
    "Mesh.ElementOrder": 1,
    "Mesh.MeshSizeFromCurvature": 0,
    "Mesh.MeshSizeFromPoints": 1,
    "Mesh.MeshSizeExtendFromBoundary": 1,
    "Mesh.RandomFactor": 1e-9,
    "Mesh.MeshSizeFactor": 1,
    "Mesh.RecombineAll": 0,
    "Mesh.SubdivisionAlgorithm": 0,
    "Mesh.MeshSizeMin": 0,
    "Mesh.MeshSizeMax": 1e22,
}


@contextmanager
def _isolated_gmsh_model(gmsh: Any, name: str):
    """Przywraca model i opcje także po błędzie w cudzej sesji Gmsh."""
    owned = not gmsh.isInitialized()
    if owned:
        gmsh.initialize(readConfigFiles=False)
    previous = gmsh.model.getCurrent()
    model_name = f"thermal_{name}_{uuid4().hex}"
    saved_options = {}
    created = False
    try:
        for option, value in _GMSH_OPTIONS.items():
            saved_options[option] = gmsh.option.getNumber(option)
            gmsh.option.setNumber(option, value)
        gmsh.model.add(model_name)
        created = True
        yield
    finally:
        if created and model_name in gmsh.model.list():
            gmsh.model.setCurrent(model_name)
            gmsh.model.remove()
        if owned:
            gmsh.finalize()
        else:
            for option, value in saved_options.items():
                gmsh.option.setNumber(option, value)
            if previous in gmsh.model.list():
                gmsh.model.setCurrent(previous)


def _point_key(point) -> tuple[float, float]:
    return tuple(round(float(value), 13) for value in point)


def _circle_key(circle: Circle) -> tuple[float, float, float]:
    return (*_point_key(circle.center), round(float(circle.radius), 13))


def _on_segment(
    point: np.ndarray, start: np.ndarray, end: np.ndarray, tolerance: float
) -> bool:
    vector = end - start
    length = np.linalg.norm(vector)
    if length <= tolerance:
        return False
    cross = vector[0] * (point[1] - start[1]) - vector[1] * (
        point[0] - start[0]
    )
    fraction = np.dot(point - start, vector) / (length * length)
    return (
        abs(cross) <= tolerance * length
        and -tolerance / length <= fraction <= 1 + tolerance / length
    )


class _CadBuilder:
    """Współdzielenie punktów i krzywych zapewnia zgodność siatki materiałów."""

    def __init__(self, gmsh: Any, spec: GeometrySpec, size: float):
        self.gmsh = gmsh
        self.spec = spec
        self.size = size
        self.point_ids: dict[tuple[float, float], int] = {}
        self.line_ids: dict[tuple[int, int], int] = {}
        self.circles: dict[tuple[float, float, float], list[int]] = {}
        self.curve_tags: dict[int, int] = {}
        self.curve_usage: Counter = Counter()
        self.region_surfaces: dict[int, list[int]] = defaultdict(list)
        anchors = []
        for region in spec.regions:
            if not isinstance(region.outer, Circle):
                anchors.extend(region.outer)
        for segment in spec.segments:
            anchors.extend((segment.start, segment.end))
        self.anchors = (
            np.unique(np.asarray(anchors, dtype=float).reshape(-1, 2), axis=0)
            if anchors
            else np.empty((0, 2))
        )
        scale = max(
            (
                float(np.ptp(self.anchors, axis=0).max())
                if len(self.anchors)
                else sqrt(spec.area)
            ),
            1e-6,
        )
        self.tolerance = scale * 1e-10

    def point(self, coordinates) -> int:
        key = _point_key(coordinates)
        if key not in self.point_ids:
            self.point_ids[key] = self.gmsh.model.geo.addPoint(
                *key, 0.0, self.size
            )
        return self.point_ids[key]

    def line(self, start, end) -> int:
        start_id, end_id = self.point(start), self.point(end)
        key = tuple(sorted((start_id, end_id)))
        if key not in self.line_ids:
            self.line_ids[key] = self.gmsh.model.geo.addLine(*key)
            matches = {
                segment.tag
                for segment in self.spec.segments
                if _on_segment(
                    np.asarray(start),
                    np.asarray(segment.start),
                    np.asarray(segment.end),
                    self.tolerance,
                )
                and _on_segment(
                    np.asarray(end),
                    np.asarray(segment.start),
                    np.asarray(segment.end),
                    self.tolerance,
                )
            }
            if len(matches) > 1:
                raise ValueError("Sprzeczne oznaczenia tej samej krzywej CAD.")
            if matches:
                self.curve_tags[self.line_ids[key]] = matches.pop()
        return self.line_ids[key] if start_id < end_id else -self.line_ids[key]

    def polygon_curves(self, vertices) -> list[int]:
        curves = []
        points = np.asarray(vertices, dtype=float)
        for start, end in zip(points, np.roll(points, -1, axis=0)):
            vector = end - start
            split = [
                point
                for point in self.anchors
                if _on_segment(point, start, end, self.tolerance)
            ]
            split.sort(key=lambda point: float(np.dot(point - start, vector)))
            for a, b in zip(split, split[1:]):
                if np.linalg.norm(b - a) > self.tolerance:
                    curves.append(self.line(a, b))
        return curves

    def circle_curves(self, circle: Circle) -> list[int]:
        key = _circle_key(circle)
        if key not in self.circles:
            center = self.point(circle.center)
            x, y = circle.center
            r = circle.radius
            points = [
                self.point(point)
                for point in ((x + r, y), (x, y + r), (x - r, y), (x, y - r))
            ]
            curves = [
                self.gmsh.model.geo.addCircleArc(
                    points[i], center, points[(i + 1) % 4]
                )
                for i in range(4)
            ]
            self.circles[key] = curves
            matches = {
                boundary.tag
                for boundary in self.spec.circle_boundaries
                if _circle_key(boundary.circle) == key
            }
            if len(matches) > 1:
                raise ValueError("Sprzeczne warunki na tym samym okręgu CAD.")
            if matches:
                tag = matches.pop()
                self.curve_tags.update({curve: tag for curve in curves})
        return self.circles[key]

    def build(self) -> None:
        for region in self.spec.regions:
            outer = (
                self.circle_curves(region.outer)
                if isinstance(region.outer, Circle)
                else self.polygon_curves(region.outer)
            )
            loops = [self.gmsh.model.geo.addCurveLoop(outer)]
            self.curve_usage.update(abs(curve) for curve in outer)
            for hole in region.holes:
                curves = self.circle_curves(hole)
                loops.append(
                    self.gmsh.model.geo.addCurveLoop(
                        [-curve for curve in reversed(curves)]
                    )
                )
                self.curve_usage.update(curves)
            surface = self.gmsh.model.geo.addPlaneSurface(loops)
            self.region_surfaces[region.region_id].append(surface)
        for curve, count in self.curve_usage.items():
            if count == 1 and curve not in self.curve_tags:
                raise ValueError(
                    f"Krzywa zewnętrzna CAD {curve} nie ma jawnego warunku"
                    " brzegowego."
                )
            if count == 2 and curve in self.curve_tags:
                raise ValueError(
                    "Interfejs materiałów nie może równocześnie być brzegiem"
                    " zewnętrznym."
                )
            if count > 2:
                raise ValueError(
                    "Do krzywej CAD przylegają więcej niż dwa obszary."
                )
        unused = set(self.spec.boundaries) - set(self.curve_tags.values())
        if unused:
            raise ValueError(
                f"Zdefiniowano nieużywane oznaczenia brzegów: {sorted(unused)}."
            )
        self.gmsh.model.geo.synchronize()
        for rid, surfaces in self.region_surfaces.items():
            self.gmsh.model.addPhysicalGroup(2, surfaces, rid)
            self.gmsh.model.setPhysicalName(
                2, rid, self.spec.region_names.get(rid, str(rid))
            )
        for tag in sorted(set(self.curve_tags.values())):
            curves = [
                curve
                for curve, assigned in self.curve_tags.items()
                if assigned == tag
            ]
            self.gmsh.model.addPhysicalGroup(1, curves, tag)
            self.gmsh.model.setPhysicalName(
                1, tag, self.spec.boundary_names.get(tag, str(tag))
            )


def _extract(
    gmsh: Any, cad: _CadBuilder
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    node_tags, coordinates, _ = gmsh.model.mesh.getNodes()
    node_tags = np.asarray(node_tags, dtype=np.int64)
    coordinates = np.asarray(coordinates, dtype=np.float64).reshape(-1, 3)[
        :, :2
    ]
    ordering = np.argsort(node_tags)
    node_tags = node_tags[ordering]
    coordinates = coordinates[ordering]
    triangles = []
    region_ids = []
    for region_id, surfaces in cad.region_surfaces.items():
        for surface in surfaces:
            types, _, connectivities = gmsh.model.mesh.getElements(2, surface)
            for element_type, connectivity in zip(types, connectivities):
                if element_type != 2:
                    raise ValueError(
                        "Generator powinien zwracać wyłącznie trójkąty"
                        " liniowe P1."
                    )
                rows = np.asarray(connectivity, dtype=np.int64).reshape(-1, 3)
                triangles.append(rows)
                region_ids.extend([region_id] * len(rows))
    triangles = np.vstack(triangles)
    edges = []
    tags = []
    for curve, tag in cad.curve_tags.items():
        types, _, connectivities = gmsh.model.mesh.getElements(1, curve)
        for element_type, connectivity in zip(types, connectivities):
            if element_type != 1:
                raise ValueError("Brzeg siatki musi zawierać liniowe odcinki.")
            rows = np.asarray(connectivity, dtype=np.int64).reshape(-1, 2)
            edges.append(rows)
            tags.extend([tag] * len(rows))
    edges = np.vstack(edges)
    # Usunięcie nieużywanych punktów konstrukcyjnych, np. środków okręgów.
    used = np.unique(triangles)
    points = coordinates[np.searchsorted(node_tags, used)]
    triangles = np.searchsorted(used, triangles).astype(np.int64)
    edges = np.searchsorted(used, edges).astype(np.int64)
    ab = points[triangles[:, 1]] - points[triangles[:, 0]]
    ac = points[triangles[:, 2]] - points[triangles[:, 0]]
    signed = ab[:, 0] * ac[:, 1] - ab[:, 1] * ac[:, 0]
    negative = signed < 0
    triangles[negative] = triangles[negative][:, [0, 2, 1]]
    return (
        points,
        triangles,
        np.asarray(region_ids, dtype=np.int64),
        edges,
        np.asarray(tags, dtype=np.int64),
    )


def boundary_edges_from_triangles(triangles: np.ndarray) -> np.ndarray:
    """
    Wektorowa detekcja topologicznego brzegu, rozwinięcie kontroli z kodu 005.
    """
    edges = np.sort(
        np.vstack(
            (triangles[:, [0, 1]], triangles[:, [1, 2]], triangles[:, [2, 0]])
        ),
        axis=1,
    )
    unique, counts = np.unique(edges, axis=0, return_counts=True)
    if np.any(counts > 2):
        raise ValueError(
            "Siatka zawiera krawędź przylegającą do więcej niż dwóch trójkątów."
        )
    return unique[counts == 1]


def validate_mesh(mesh: MeshData) -> dict[str, float]:
    """
    Kontrola geometrii i pełności etykiet, bez testowania kotwic fizycznych.
    """
    points = mesh.points
    triangles = mesh.triangles
    if (
        points.ndim != 2
        or points.shape[1] != 2
        or triangles.ndim != 2
        or triangles.shape[1] != 3
    ):
        raise ValueError("Oczekiwano punktów (n,2) i trójkątów (m,3).")
    if not np.all(np.isfinite(points)) or len(triangles) == 0:
        raise ValueError(
            "Siatka musi być niepusta i mieć skończone współrzędne."
        )
    if not np.issubdtype(triangles.dtype, np.integer):
        raise ValueError("Indeksy trójkątów muszą być całkowite.")
    if triangles.min() < 0 or triangles.max() >= len(points):
        raise ValueError("Indeks węzła trójkąta wykracza poza tablicę punktów.")
    if (
        mesh.boundary_edges.ndim != 2
        or mesh.boundary_edges.shape[1] != 2
        or not np.issubdtype(mesh.boundary_edges.dtype, np.integer)
    ):
        raise ValueError(
            "Krawędzie brzegowe wymagają całkowitej tablicy (nb,2)."
        )
    vectors = points[triangles[:, 1:]] - points[triangles[:, 0, None]]
    areas = (
        vectors[:, 0, 0] * vectors[:, 1, 1]
        - vectors[:, 0, 1] * vectors[:, 1, 0]
    ) / 2
    if np.any(areas <= 0):
        raise ValueError(
            "Wykryto niedodatnie pole albo niezgodną orientację trójkąta."
        )
    expected = boundary_edges_from_triangles(triangles)
    actual = np.sort(mesh.boundary_edges, axis=1)
    actual = actual[np.lexsort((actual[:, 1], actual[:, 0]))]
    if actual.shape != expected.shape or not np.array_equal(actual, expected):
        raise ValueError(
            "Oznaczone krawędzie nie pokrywają dokładnie topologicznego brzegu"
            " siatki."
        )
    if mesh.region_ids.shape != (
        len(triangles),
    ) or mesh.boundary_tags.shape != (len(mesh.boundary_edges),):
        raise ValueError(
            "Liczba etykiet nie odpowiada liczbie elementów lub krawędzi."
        )
    if not np.issubdtype(
        mesh.region_ids.dtype, np.integer
    ) or not np.issubdtype(mesh.boundary_tags.dtype, np.integer):
        raise ValueError("Oznaczenia regionów i brzegów muszą być całkowite.")
    _, boundary_degree = np.unique(actual, return_counts=True)
    if np.any(boundary_degree != 2):
        raise ValueError(
            "Brzeg musi tworzyć zamknięte pętle bez połączeń obszarów wyłącznie"
            " w punkcie."
        )
    if not set(np.unique(mesh.region_ids)).issubset(mesh.materials):
        raise ValueError("Brak materiału dla części elementów siatki.")
    if not set(np.unique(mesh.boundary_tags)).issubset(mesh.boundaries):
        raise ValueError("Brak warunku dla części krawędzi siatki.")
    lengths_squared = np.sum(
        (points[triangles] - points[np.roll(triangles, -1, axis=1)]) ** 2,
        axis=2,
    )
    quality = 4 * sqrt(3) * areas / lengths_squared.sum(axis=1)
    return {
        "minimum_area": float(areas.min()),
        "minimum_quality": float(quality.min()),
        "mean_quality": float(quality.mean()),
        "mesh_area": float(areas.sum()),
    }


def generate_mesh(
    spec: GeometrySpec,
    target_size: float | None = None,
    target_nodes: int | None = None,
) -> MeshData:
    """Generuje siatkę. target_nodes to przybliżona liczba wszystkich węzłów.

    Co najwyżej cztery próby dopasowania h, ze zwrotem rzeczywistej liczby
    węzłów.
    Przy zadanych temperaturach liczbę niewiadomych ustala dopiero montaż FEM.
    """
    spec.validate()
    if target_size is not None and target_nodes is not None:
        raise ValueError(
            "Podaj target_size albo target_nodes, nie oba równocześnie."
        )
    if target_nodes is not None and (
        isinstance(target_nodes, bool)
        or int(target_nodes) != target_nodes
        or target_nodes < 8
    ):
        raise ValueError(
            "target_nodes musi być liczbą całkowitą nie mniejszą niż 8."
        )
    size = (
        float(target_size)
        if target_size is not None
        else sqrt(spec.area / (target_nodes or 500)) * 1.1
    )
    if not np.isfinite(size) or size <= 0:
        raise ValueError("Rozmiar elementów musi być dodatni i skończony.")
    try:
        import gmsh
    except (ImportError, OSError) as exc:
        raise RuntimeError(
            "Nie można wczytać Gmsh. Zainstaluj zależności projektu i"
            " bibliotekę systemową libGLU."
        ) from exc
    with _GMSH_LOCK:
        with _isolated_gmsh_model(gmsh, spec.name):
            cad = _CadBuilder(gmsh, spec, size)
            cad.build()
            attempts = 4 if target_nodes is not None else 1
            for attempt in range(attempts):
                gmsh.option.setNumber("Mesh.MeshSizeMin", size * 0.01)
                gmsh.option.setNumber("Mesh.MeshSizeMax", size)
                gmsh.model.mesh.setSize(gmsh.model.getEntities(0), size)
                for circle_key, curves in cad.circles.items():
                    subdivisions = max(8, ceil(pi * circle_key[2] / (2 * size)))
                    for curve in curves:
                        gmsh.model.mesh.setTransfiniteCurve(
                            curve, subdivisions + 1
                        )
                gmsh.model.mesh.generate(2)
                arrays = _extract(gmsh, cad)
                actual = len(arrays[0])
                if (
                    target_nodes is None
                    or abs(actual / target_nodes - 1) < 0.12
                    or attempt == attempts - 1
                ):
                    break
                next_size = size * sqrt(actual / target_nodes)
                gmsh.model.mesh.clear()
                size = next_size
            metadata = deepcopy(spec.metadata)
            metadata.update(
                name=spec.name,
                variant=spec.variant,
                parameters=deepcopy(spec.parameters),
                target_nodes=target_nodes,
                target_size=target_size,
                actual_nodes=actual,
                mesh_size=size,
                meshing_attempts=attempt + 1,
                gmsh_version=gmsh.__version__,
                geometry_area=spec.area,
                mesher=(
                    "Gmsh Frontal-Delaunay, P1, shared CAD curves, circle"
                    " subdivisions >=32"
                ),
            )
            mesh = MeshData(
                *arrays,
                deepcopy(spec.materials),
                deepcopy(spec.sources),
                deepcopy(spec.boundaries),
                deepcopy(spec.boundary_names),
                deepcopy(spec.region_names),
                spec.depth,
                metadata,
            )
            mesh.metadata.update(validate_mesh(mesh))
            mesh.metadata["relative_area_error"] = (
                mesh.metadata["mesh_area"] - spec.area
            ) / spec.area
            if powers := metadata.get("source_powers"):
                tri_points = mesh.points[mesh.triangles]
                a = tri_points[:, 1] - tri_points[:, 0]
                b = tri_points[:, 2] - tri_points[:, 0]
                areas = (a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]) / 2
                corrections = {}
                for rid, power in powers.items():
                    analytic = mesh.sources[rid]
                    discrete = float(power) / (
                        float(areas[mesh.region_ids == rid].sum()) * mesh.depth
                    )
                    mesh.sources[rid] = discrete
                    corrections[rid] = {
                        "analytic_source": analytic,
                        "discretized_source": discrete,
                        "correction_ratio": discrete / analytic,
                    }
                mesh.metadata["source_normalization"] = corrections
            return mesh
