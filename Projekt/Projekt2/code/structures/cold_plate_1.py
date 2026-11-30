"""Płyta z kanałami i pasmami grzania o zadanej całkowitej mocy."""

from fem.data import BoundaryCondition
from fem.geometry import Circle, GeometrySpec, validate_circles
from .common import mark_heating_bands, parameters, positive


def build(**overrides) -> GeometrySpec:
    p = parameters(
        dict(
            width=0.100,
            height=0.014,
            depth=0.150,
            radius=0.003,
            centers=((0.085, 0.005),),
            heating_bands=((0.010, 0.030, 60.0),),
            conductivity=180.0,
            coefficient=2000.0,
            coolant=20.0,
        ),
        overrides,
    )
    positive(
        **{
            k: p[k]
            for k in ("width", "height", "depth", "radius", "coefficient")
        }
    )
    circles = tuple(
        Circle(tuple(center), p["radius"]) for center in p["centers"]
    )
    if not circles or not p["heating_bands"]:
        raise ValueError(
            "Płyta wymaga kanału i co najmniej jednego pasma grzania."
        )
    validate_circles(circles, p["width"], p["height"])
    spec = GeometrySpec("cold_plate_1", "start", p["depth"], parameters=p)
    spec.add_material(1, "aluminium", p["conductivity"])
    spec.add_rectangle(1, 0.0, 0.0, p["width"], p["height"], circles)
    spec.add_boundary(1, "insulated", BoundaryCondition("neumann"))
    for start, end in (
        ((0.0, 0.0), (p["width"], 0.0)),
        ((0.0, 0.0), (0.0, p["height"])),
        ((p["width"], 0.0), (p["width"], p["height"])),
    ):
        spec.mark_segment(1, start, end)
    # Duża liczba kanałów nie może wejść w zakres etykiet pasm grzania.
    heated_tags = mark_heating_bands(
        spec,
        p["width"],
        p["height"],
        tuple(p["heating_bands"]),
        1,
        first_tag=max(100, 10 + len(circles)),
    )
    for index, circle in enumerate(circles, 10):
        spec.add_boundary(
            index,
            f"cooling_channel_{index-9}",
            BoundaryCondition(
                "robin", coefficient=p["coefficient"], ambient=p["coolant"]
            ),
        )
        spec.mark_circle(index, circle)
    spec.metadata = dict(
        heating_tags=heated_tags,
        cooling_tags=list(range(10, 10 + len(circles))),
        prescribed_power=sum(band[2] for band in p["heating_bands"]),
        ambient_temperature=p["coolant"],
        metric_goal="lower_heated_band_temperature",
    )
    spec.validate()
    return spec
