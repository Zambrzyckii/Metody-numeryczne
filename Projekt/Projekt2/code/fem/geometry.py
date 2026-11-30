"""
Małe deklaratywne API geometrii. Brzegi są oznaczane przed generowaniem siatki.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from math import pi
from numbers import Integral
from typing import Any

import numpy as np

from .data import BoundaryCondition, Material

Point = tuple[float, float]


@dataclass(frozen=True)
class Circle:
    center: Point
    radius: float

    def __post_init__(self) -> None:
        center = np.asarray(self.center, dtype=float)
        if (
            center.shape != (2,)
            or not np.all(np.isfinite(center))
            or not np.isfinite(self.radius)
            or self.radius <= 0
        ):
            raise ValueError(
                "Okrąg wymaga skończonego środka i dodatniego promienia."
            )


@dataclass(frozen=True)
class Region:
    """Pełny obszar materiału, ewentualnie z wyłączonymi kołami."""

    region_id: int
    outer: tuple[Point, ...] | Circle
    holes: tuple[Circle, ...] = ()

    @property
    def area(self) -> float:
        if isinstance(self.outer, Circle):
            outer_area = pi * self.outer.radius**2
        else:
            points = np.asarray(self.outer, dtype=float)
            points = points - points[0]
            outer_area = (
                abs(
                    float(
                        np.dot(points[:, 0], np.roll(points[:, 1], -1))
                        - np.dot(points[:, 1], np.roll(points[:, 0], -1))
                    )
                )
                / 2
            )
        return outer_area - sum(pi * hole.radius**2 for hole in self.holes)


@dataclass(frozen=True)
class BoundarySegment:
    start: Point
    end: Point
    tag: int


@dataclass(frozen=True)
class BoundaryCircle:
    circle: Circle
    tag: int


@dataclass
class GeometrySpec:
    """Geometria CAD, etykiety fizyczne i parametry porównania wariantów."""

    name: str
    variant: str = "custom"
    depth: float = 1.0
    regions: list[Region] = field(default_factory=list)
    materials: dict[int, Material] = field(default_factory=dict)
    sources: dict[int, float] = field(default_factory=dict)
    boundaries: dict[int, BoundaryCondition] = field(default_factory=dict)
    boundary_names: dict[int, str] = field(default_factory=dict)
    region_names: dict[int, str] = field(default_factory=dict)
    segments: list[BoundarySegment] = field(default_factory=list)
    circle_boundaries: list[BoundaryCircle] = field(default_factory=list)
    parameters: dict[str, Any] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def area(self) -> float:
        return sum(region.area for region in self.regions)

    def add_material(
        self,
        region_id: int,
        name: str,
        conductivity: float,
        source: float = 0.0,
    ) -> None:
        """Przypisuje materiał i źródło W/m³ do jawnego numeru regionu."""
        _validate_tag(region_id)
        if region_id in self.materials:
            raise ValueError(f"Powtórzony identyfikator materiału {region_id}.")
        self.materials[region_id] = Material(name, conductivity)
        self.sources[region_id] = float(source)
        self.region_names[region_id] = name

    def add_boundary(
        self, tag: int, name: str, condition: BoundaryCondition
    ) -> None:
        _validate_tag(tag)
        if (
            not isinstance(name, str)
            or not name.strip()
            or not isinstance(condition, BoundaryCondition)
        ):
            raise ValueError(
                "Brzeg wymaga niepustej nazwy i obiektu BoundaryCondition."
            )
        if tag in self.boundaries:
            raise ValueError(f"Powtórzony identyfikator brzegu {tag}.")
        self.boundaries[tag] = condition
        self.boundary_names[tag] = name

    def add_rectangle(
        self,
        region_id: int,
        x: float,
        y: float,
        width: float,
        height: float,
        holes: tuple[Circle, ...] = (),
    ) -> None:
        if width <= 0 or height <= 0:
            raise ValueError("Szerokość i wysokość obszaru muszą być dodatnie.")
        self.add_polygon(
            region_id,
            ((x, y), (x + width, y), (x + width, y + height), (x, y + height)),
            holes,
        )

    def add_polygon(
        self,
        region_id: int,
        vertices: tuple[Point, ...],
        holes: tuple[Circle, ...] = (),
    ) -> None:
        normalized = tuple(map(tuple, _validated_polygon(vertices)))
        self.regions.append(Region(region_id, normalized, holes))

    def add_circle_region(
        self, region_id: int, circle: Circle, holes: tuple[Circle, ...] = ()
    ) -> None:
        self.regions.append(Region(region_id, circle, holes))

    def mark_segment(self, tag: int, start: Point, end: Point) -> None:
        _validate_tag(tag)
        points = np.asarray((start, end), dtype=float)
        if (
            points.shape != (2, 2)
            or not np.all(np.isfinite(points))
            or np.linalg.norm(points[1] - points[0]) <= 0
        ):
            raise ValueError(
                "Oznaczony odcinek wymaga dwóch różnych skończonych punktów 2D."
            )
        self.segments.append(BoundarySegment(start, end, tag))

    def mark_circle(self, tag: int, circle: Circle) -> None:
        _validate_tag(tag)
        self.circle_boundaries.append(BoundaryCircle(circle, tag))

    def validate(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Geometria wymaga niepustej nazwy.")
        if not np.isfinite(self.depth) or self.depth <= 0:
            raise ValueError("Wymiar depth=L_z musi być dodatni i skończony.")
        if not self.regions or not np.isfinite(self.area) or self.area <= 0:
            raise ValueError(
                "Geometria wymaga niepustych obszarów materiałowych."
            )
        for tag, material in self.materials.items():
            _validate_tag(tag)
            if not isinstance(material, Material):
                raise ValueError("Każdy materiał musi być obiektem Material.")
        if not set(self.sources).issubset(self.materials):
            raise ValueError(
                "Źródło ciepła wskazuje nieznany region materiałowy."
            )
        for tag, condition in self.boundaries.items():
            _validate_tag(tag)
            if not isinstance(condition, BoundaryCondition):
                raise ValueError(
                    "Każdy warunek musi być obiektem BoundaryCondition."
                )
        for region in self.regions:
            _validate_tag(region.region_id)
            _validate_region_geometry(region)
            if region.area <= 0 or region.region_id not in self.materials:
                raise ValueError(
                    "Region ma niepoprawne pole albo brak przypisanego"
                    " materiału."
                )
            if not np.isfinite(self.sources.get(region.region_id, 0.0)):
                raise ValueError("Źródło ciepła musi być skończone.")
        for boundary in [*self.segments, *self.circle_boundaries]:
            _validate_tag(boundary.tag)
            if boundary.tag not in self.boundaries:
                raise ValueError(
                    f"Brak warunku dla oznaczenia brzegu {boundary.tag}."
                )
        for index, first in enumerate(self.regions):
            for second in self.regions[index + 1 :]:
                if _regions_overlap(first, second):
                    raise ValueError(
                        f"Obszary materiałowe {first.region_id} i"
                        f" {second.region_id} nakładają się."
                    )


def validate_circles(
    circles: tuple[Circle, ...],
    width: float,
    height: float,
    *,
    bottom: float = 0.0,
) -> None:
    """Sprawdza rozłączne koła i dodatnie odstępy od prostokątnej otoczki."""
    for index, circle in enumerate(circles):
        x, y = circle.center
        if not (
            circle.radius < x < width - circle.radius
            and bottom + circle.radius < y < bottom + height - circle.radius
        ):
            raise ValueError(
                "Koło musi leżeć ściśle wewnątrz obszaru materiałowego."
            )
        for other in circles[index + 1 :]:
            if (
                np.linalg.norm(np.subtract(circle.center, other.center))
                <= circle.radius + other.radius
            ):
                raise ValueError("Koła nie mogą się przecinać ani stykać.")


def _validate_tag(tag: int) -> None:
    if isinstance(tag, bool) or not isinstance(tag, Integral) or tag <= 0:
        raise ValueError(
            "Identyfikator materiału lub brzegu musi być dodatnią liczbą"
            " całkowitą."
        )


def _tolerance(points: np.ndarray) -> float:
    scale = max(float(np.ptp(points, axis=0).max()), 1e-12)
    return scale * 1e-10 + np.finfo(float).eps * float(np.abs(points).max()) * 8


def _cross(first: np.ndarray, second: np.ndarray) -> float:
    return float(first[0] * second[1] - first[1] * second[0])


def _on_line(point, line, tolerance: float) -> bool:
    start, end = np.asarray(line)
    vector = end - start
    length = np.linalg.norm(vector)
    along = float(np.dot(np.asarray(point) - start, vector))
    return (
        abs(_cross(vector, np.asarray(point) - start)) <= tolerance * length
        and -tolerance * length <= along <= length**2 + tolerance * length
    )


def _curve_intersections(
    first, second, tolerance: float
) -> tuple[list[np.ndarray], bool]:
    """Dokładne przecięcia odcinków i okręgów oraz flaga wspólnego łuku."""
    if isinstance(first, Circle) and isinstance(second, Circle):
        a, b = np.asarray(first.center), np.asarray(second.center)
        vector = b - a
        distance = np.linalg.norm(vector)
        r, s = first.radius, second.radius
        if distance <= tolerance:
            return [], abs(r - s) <= tolerance
        if distance > r + s + tolerance or distance < abs(r - s) - tolerance:
            return [], False
        along = (r * r - s * s + distance * distance) / (2 * distance)
        height = np.sqrt(max(0.0, r * r - along * along))
        unit = vector / distance
        midpoint = a + along * unit
        offset = height * np.array((-unit[1], unit[0]))
        return [midpoint + offset, midpoint - offset], False
    if isinstance(second, Circle):
        return _curve_intersections(second, first, tolerance)
    if isinstance(first, Circle):
        start, end = np.asarray(second)
        vector = end - start
        length = np.linalg.norm(vector)
        unit = vector / length
        projection = float(np.dot(np.asarray(first.center) - start, unit))
        closest = start + projection * unit
        height_squared = first.radius**2 - float(
            np.sum((closest - first.center) ** 2)
        )
        if height_squared < -tolerance * (2 * first.radius + tolerance):
            return [], False
        offset = np.sqrt(max(0.0, height_squared))
        return [
            start + along * unit
            for along in (projection - offset, projection + offset)
            if -tolerance <= along <= length + tolerance
        ], False
    a, b = np.asarray(first)
    c, d = np.asarray(second)
    v, w = b - a, d - c
    denominator = _cross(v, w)
    if abs(denominator) <= tolerance * max(
        np.linalg.norm(v), np.linalg.norm(w)
    ):
        if abs(_cross(c - a, v)) > tolerance * np.linalg.norm(v):
            return [], False
        points = [
            p
            for p in (a, b, c, d)
            if _on_line(p, (a, b), tolerance) and _on_line(p, (c, d), tolerance)
        ]
        shared = any(
            np.linalg.norm(p - q) > tolerance for p in points for q in points
        )
        return points, shared
    parameter = _cross(c - a, w) / denominator
    point = a + parameter * v
    if _on_line(point, (a, b), tolerance) and _on_line(
        point, (c, d), tolerance
    ):
        return [point], False
    return [], False


def _validated_polygon(vertices) -> np.ndarray:
    points = np.asarray(vertices, dtype=float)
    if (
        points.ndim != 2
        or points.shape[1] != 2
        or len(points) < 3
        or not np.all(np.isfinite(points))
    ):
        raise ValueError(
            "Wielokąt wymaga co najmniej trzech skończonych punktów 2D."
        )
    tolerance = _tolerance(points)
    shifted = points - points[0]
    signed_area = (
        sum(_cross(a, b) for a, b in zip(shifted, np.roll(shifted, -1, axis=0)))
        / 2
    )
    if abs(signed_area) <= tolerance * float(np.ptp(points, axis=0).max()):
        raise ValueError("Wielokąt ma zerowe pole.")
    edges = list(zip(points, np.roll(points, -1, axis=0)))
    for index, edge in enumerate(edges):
        if np.linalg.norm(edge[1] - edge[0]) <= tolerance:
            raise ValueError("Wielokąt zawiera krawędź o zerowej długości.")
        for other_index in range(index + 1, len(edges)):
            intersections, shared = _curve_intersections(
                edge, edges[other_index], tolerance
            )
            adjacent = other_index == index + 1 or (
                index == 0 and other_index == len(edges) - 1
            )
            if shared or (intersections and not adjacent):
                raise ValueError(
                    "Wielokąt musi być prosty, bez samoprzecięć i powielonych"
                    " krawędzi."
                )
    return points if signed_area > 0 else points[::-1]


def _inside_shape(point, shape, tolerance: float) -> bool:
    """Ścisłe wnętrze. Punkt na brzegu nie jest punktem wewnętrznym."""
    if isinstance(shape, Circle):
        return (
            np.linalg.norm(np.asarray(point) - shape.center)
            < shape.radius - tolerance
        )
    points = np.asarray(shape)
    inside = False
    x, y = point
    for a, b in zip(points, np.roll(points, -1, axis=0)):
        if _on_line(point, (a, b), tolerance):
            return False
        if (a[1] > y) != (b[1] > y) and x < a[0] + (y - a[1]) * (
            b[0] - a[0]
        ) / (b[1] - a[1]):
            inside = not inside
    return inside


def _inside_region(point, region: Region, tolerance: float) -> bool:
    return _inside_shape(point, region.outer, tolerance) and all(
        np.linalg.norm(np.asarray(point) - hole.center)
        > hole.radius + tolerance
        for hole in region.holes
    )


def _region_curves(region: Region):
    if isinstance(region.outer, Circle):
        curves = [(region.outer, 1)]
    else:
        points = _validated_polygon(region.outer)
        curves = [
            ((a, b), 1) for a, b in zip(points, np.roll(points, -1, axis=0))
        ]
    return curves + [(hole, -1) for hole in region.holes]


def _region_extent(region: Region) -> np.ndarray:
    if isinstance(region.outer, Circle):
        center = np.asarray(region.outer.center)
        return np.array(
            (center - region.outer.radius, center + region.outer.radius)
        )
    return np.asarray(region.outer)


def _validate_region_geometry(region: Region) -> None:
    tolerance = _tolerance(_region_extent(region))
    if not isinstance(region.outer, Circle):
        _validated_polygon(region.outer)
    for index, hole in enumerate(region.holes):
        if not isinstance(hole, Circle):
            raise ValueError("Otwory muszą być obiektami Circle.")
        if isinstance(region.outer, Circle):
            contained = (
                np.linalg.norm(np.subtract(hole.center, region.outer.center))
                + hole.radius
                < region.outer.radius - tolerance
            )
        else:
            points = np.asarray(region.outer)
            distances = []
            for a, b in zip(points, np.roll(points, -1, axis=0)):
                fraction = np.clip(
                    np.dot(np.asarray(hole.center) - a, b - a)
                    / np.sum((b - a) ** 2),
                    0.0,
                    1.0,
                )
                distances.append(
                    np.linalg.norm(
                        np.asarray(hole.center) - (a + fraction * (b - a))
                    )
                )
            contained = (
                _inside_shape(hole.center, region.outer, tolerance)
                and min(distances) > hole.radius + tolerance
            )
        if not contained:
            raise ValueError(
                "Otwór musi leżeć ściśle wewnątrz swojego obszaru"
                " materiałowego."
            )
        for other in region.holes[index + 1 :]:
            if (
                np.linalg.norm(np.subtract(hole.center, other.center))
                <= hole.radius + other.radius + tolerance
            ):
                raise ValueError(
                    "Otwory jednego regionu nie mogą się przecinać ani stykać."
                )


def _curve_midpoints(curve, cuts: list[np.ndarray], tolerance: float):
    if isinstance(curve, Circle):
        parameters = [0.0, 2 * pi]
        for point in cuts:
            offset = point - np.asarray(curve.center)
            parameters.append(
                float(np.arctan2(offset[1], offset[0]) % (2 * pi))
            )
        scale = curve.radius
        evaluate = lambda t: np.asarray(curve.center) + curve.radius * np.array(
            (np.cos(t), np.sin(t))
        )
    else:
        a, b = curve
        vector = b - a
        scale = np.linalg.norm(vector)
        parameters = [0.0, 1.0] + [
            float(
                np.clip(
                    np.dot(point - a, vector) / np.dot(vector, vector), 0.0, 1.0
                )
            )
            for point in cuts
        ]
        evaluate = lambda t: a + t * vector
    parameters.sort()
    return [
        evaluate((a + b) / 2)
        for a, b in zip(parameters, parameters[1:])
        if (b - a) * scale > tolerance
    ]


def _regions_overlap(first: Region, second: Region) -> bool:
    """Szuka wspólnego wnętrza po podziale brzegów we wszystkich przecięciach.

    Wspólna krzywa o przeciwnych stronach materiałowych to poprawny interfejs.
    Okręgi są sprawdzane analitycznie, bez przybliżania próbnym wielokątem.
    """
    extent_a, extent_b = _region_extent(first), _region_extent(second)
    tolerance = _tolerance(np.vstack((extent_a, extent_b)))
    if np.any(
        np.minimum(extent_a.max(axis=0), extent_b.max(axis=0))
        - np.maximum(extent_a.min(axis=0), extent_b.min(axis=0))
        <= tolerance
    ):
        return False
    curves_a, curves_b = _region_curves(first), _region_curves(second)
    cuts_a = [[] for _ in curves_a]
    cuts_b = [[] for _ in curves_b]
    for i, (curve_a, side_a) in enumerate(curves_a):
        for j, (curve_b, side_b) in enumerate(curves_b):
            points, shared = _curve_intersections(curve_a, curve_b, tolerance)
            cuts_a[i].extend(points)
            cuts_b[j].extend(points)
            if shared:
                same_side = (
                    side_a == side_b
                    if isinstance(curve_a, Circle)
                    else np.dot(
                        curve_a[1] - curve_a[0], curve_b[1] - curve_b[0]
                    )
                    > 0
                )
                if same_side:
                    return True
    for curves, cuts, other in (
        (curves_a, cuts_a, second),
        (curves_b, cuts_b, first),
    ):
        for (curve, _), intersections in zip(curves, cuts):
            if any(
                _inside_region(point, other, tolerance)
                for point in _curve_midpoints(curve, intersections, tolerance)
            ):
                return True
    return False
