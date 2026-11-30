"""Budowanie geometrii wkładki formy z parametrami użytkownika."""

from fem.data import BoundaryCondition
from fem.geometry import Circle, GeometrySpec, validate_circles
from .common import mark_rectangle, parameters, positive


def build(**overrides) -> GeometrySpec:
    defaults = dict(
        width=0.120,
        height=0.050,
        depth=0.200,
        radius=0.005,
        centers=((0.025, 0.012),),
        conductivity=25.0,
        power=240.0,
        coefficient=1500.0,
        coolant=25.0,
    )
    p = parameters(defaults, overrides)
    positive(
        **{
            k: p[k]
            for k in (
                "width",
                "height",
                "depth",
                "radius",
                "power",
                "coefficient",
            )
        }
    )
    circles = tuple(
        Circle(tuple(center), p["radius"]) for center in p["centers"]
    )
    if not circles:
        raise ValueError("Wkładka wymaga co najmniej jednego kanału.")
    validate_circles(circles, p["width"], p["height"])
    spec = GeometrySpec("mold_1", "start", p["depth"], parameters=p)
    spec.add_material(1, "steel", p["conductivity"])
    spec.add_rectangle(1, 0.0, 0.0, p["width"], p["height"], circles)
    spec.add_boundary(
        1,
        "heated_top",
        BoundaryCondition(
            "neumann", value=-p["power"] / (p["width"] * p["depth"])
        ),
    )
    spec.add_boundary(2, "insulated", BoundaryCondition("neumann"))
    mark_rectangle(spec, p["width"], p["height"], 2, 2, 1, 2)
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
        heating_tags=[1],
        cooling_tags=list(range(10, 10 + len(circles))),
        prescribed_power=p["power"],
        ambient_temperature=p["coolant"],
        metric_goal="lower_hot_surface_temperature",
        physical_assumption="straight channels, invariant z",
    )
    spec.validate()
    return spec
