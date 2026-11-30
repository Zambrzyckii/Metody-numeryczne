"""Budowanie geometrii radiatora z podaną podstawą i żebrami."""

from fem.data import BoundaryCondition
from fem.geometry import GeometrySpec
from .common import mark_heating_bands, parameters, positive


def build(**overrides) -> GeometrySpec:
    p = parameters(
        dict(
            width=0.080,
            base_height=0.005,
            fin_height=0.025,
            fin_width=0.001,
            fin_centers=(0.040,),
            depth=0.200,
            conductivity=180.0,
            coefficient=20.0,
            ambient=25.0,
            heating_bands=((0.020, 0.060, 30.0),),
        ),
        overrides,
    )
    positive(
        **{
            k: p[k]
            for k in (
                "width",
                "base_height",
                "fin_height",
                "fin_width",
                "depth",
                "coefficient",
            )
        }
    )
    centers = sorted(p["fin_centers"])
    if not centers or not p["heating_bands"]:
        raise ValueError(
            "Radiator wymaga co najmniej jednego żebra i pasma grzania."
        )
    intervals = [
        (c - p["fin_width"] / 2, c + p["fin_width"] / 2) for c in centers
    ]
    if (
        intervals[0][0] <= 0
        or intervals[-1][1] >= p["width"]
        or any(b >= c for (_, b), (c, _) in zip(intervals, intervals[1:]))
    ):
        raise ValueError(
            "Żebra muszą być rozłączne i leżeć wewnątrz szerokości podstawy."
        )
    base = p["base_height"]
    top = base + p["fin_height"]
    vertices = [(0.0, 0.0), (p["width"], 0.0), (p["width"], base)]
    for left, right in reversed(intervals):
        vertices.extend(
            ((right, base), (right, top), (left, top), (left, base))
        )
    vertices.append((0.0, base))
    spec = GeometrySpec("heatsink_1", "start", p["depth"], parameters=p)
    spec.add_material(1, "aluminium", p["conductivity"])
    spec.add_polygon(1, tuple(vertices))
    spec.add_boundary(
        1,
        "air_convection",
        BoundaryCondition(
            "robin", coefficient=p["coefficient"], ambient=p["ambient"]
        ),
    )
    for index in range(1, len(vertices)):
        spec.mark_segment(
            1, vertices[index], vertices[(index + 1) % len(vertices)]
        )
    heating_tags = mark_heating_bands(
        spec, p["width"], 0.0, tuple(p["heating_bands"]), 2
    )
    if any(segment.tag == 2 for segment in spec.segments):
        spec.add_boundary(2, "insulated_bottom", BoundaryCondition("neumann"))
    spec.metadata = dict(
        heating_tags=heating_tags,
        cooling_tags=[1],
        prescribed_power=sum(b[2] for b in p["heating_bands"]),
        ambient_temperature=p["ambient"],
        metric_goal="lower_thermal_resistance",
        physical_assumption="fixed h, no airflow computation",
    )
    spec.validate()
    return spec
