"""Wspólne małe operacje definicji struktur, bez uruchamiania obliczeń."""

from __future__ import annotations
from typing import Any
import numpy as np
from fem.data import BoundaryCondition
from fem.geometry import GeometrySpec


def parameters(
    defaults: dict[str, Any], overrides: dict[str, Any]
) -> dict[str, Any]:
    unknown = overrides.keys() - defaults.keys()
    if unknown:
        raise ValueError(f"Nieznane parametry struktury: {sorted(unknown)}.")
    return defaults | overrides


def positive(**values: float) -> None:
    for name, value in values.items():
        if not np.isfinite(value) or value <= 0:
            raise ValueError(f"Parametr {name} musi być dodatni i skończony.")


def mark_rectangle(
    spec: GeometrySpec,
    width: float,
    height: float,
    bottom: int,
    right: int,
    top: int,
    left: int,
) -> None:
    spec.mark_segment(bottom, (0.0, 0.0), (width, 0.0))
    spec.mark_segment(right, (width, 0.0), (width, height))
    spec.mark_segment(top, (width, height), (0.0, height))
    spec.mark_segment(left, (0.0, height), (0.0, 0.0))


def mark_heating_bands(
    spec: GeometrySpec,
    width: float,
    y: float,
    bands: tuple[tuple[float, float, float], ...],
    insulation_tag: int,
    first_tag: int = 100,
) -> list[int]:
    """Pasma (x_lewe,x_prawe,moc_W), poza nimi jawny brzeg izolowany."""
    ordered = sorted(bands)
    tags = []
    previous = 0.0
    for index, (left, right, power) in enumerate(ordered):
        if (
            not (0 <= left < right <= width)
            or left < previous
            or not np.isfinite(power)
            or power <= 0
        ):
            raise ValueError(
                "Pasma grzania muszą być rozłączne, wewnątrz szerokości i mieć"
                " dodatnią moc."
            )
        if left > previous:
            spec.mark_segment(insulation_tag, (previous, y), (left, y))
        tag = first_tag + index
        spec.add_boundary(
            tag,
            f"heated_band_{index+1}",
            BoundaryCondition(
                "neumann", value=-power / ((right - left) * spec.depth)
            ),
        )
        spec.mark_segment(tag, (left, y), (right, y))
        tags.append(tag)
        previous = right
    if previous < width:
        spec.mark_segment(insulation_tag, (previous, y), (width, y))
    return tags
