"""Podłoga: izolacja, jastrych, pokrycie oraz materialna ścianka rury."""

from fem.data import BoundaryCondition
from fem.geometry import Circle, GeometrySpec, validate_circles
from .common import parameters, positive


def build(**overrides) -> GeometrySpec:
    p = parameters(
        dict(
            width=0.150,
            insulation_height=0.010,
            screed_height=0.070,
            cover_height=0.010,
            pipe_center_height=0.020,
            inner_radius=0.006,
            outer_radius=0.008,
            depth=1.0,
            insulation_conductivity=0.035,
            screed_conductivity=1.4,
            cover_conductivity=1.0,
            pipe_conductivity=0.4,
            water_coefficient=500.0,
            water_temperature=35.0,
            top_coefficient=8.0,
            room_temperature=20.0,
            bottom_coefficient=5.0,
            bottom_temperature=10.0,
        ),
        overrides,
    )
    positive(
        **{
            k: p[k]
            for k in (
                "width",
                "insulation_height",
                "screed_height",
                "cover_height",
                "inner_radius",
                "outer_radius",
                "depth",
                "water_coefficient",
                "top_coefficient",
                "bottom_coefficient",
            )
        }
    )
    if p["inner_radius"] >= p["outer_radius"]:
        raise ValueError(
            "Promień wewnętrzny rury musi być mniejszy od zewnętrznego."
        )
    y0 = p["insulation_height"]
    y1 = y0 + p["screed_height"]
    height = y1 + p["cover_height"]
    center = (p["width"] / 2, y0 + p["pipe_center_height"])
    outer = Circle(center, p["outer_radius"])
    inner = Circle(center, p["inner_radius"])
    validate_circles((outer,), p["width"], p["screed_height"], bottom=y0)
    spec = GeometrySpec("floor_1", "start", p["depth"], parameters=p)
    for rid, name in (
        (1, "insulation"),
        (2, "screed"),
        (3, "cover"),
        (4, "pipe"),
    ):
        spec.add_material(rid, name, p[f"{name}_conductivity"])
    spec.add_rectangle(1, 0.0, 0.0, p["width"], y0)
    spec.add_rectangle(2, 0.0, y0, p["width"], p["screed_height"], (outer,))
    spec.add_rectangle(3, 0.0, y1, p["width"], p["cover_height"])
    spec.add_circle_region(4, outer, (inner,))
    spec.add_boundary(
        1,
        "room",
        BoundaryCondition(
            "robin",
            coefficient=p["top_coefficient"],
            ambient=p["room_temperature"],
        ),
    )
    spec.add_boundary(
        2,
        "bottom_loss",
        BoundaryCondition(
            "robin",
            coefficient=p["bottom_coefficient"],
            ambient=p["bottom_temperature"],
        ),
    )
    spec.add_boundary(3, "symmetry", BoundaryCondition("neumann"))
    spec.add_boundary(
        4,
        "water",
        BoundaryCondition(
            "robin",
            coefficient=p["water_coefficient"],
            ambient=p["water_temperature"],
        ),
    )
    spec.mark_segment(1, (0.0, height), (p["width"], height))
    spec.mark_segment(2, (0.0, 0.0), (p["width"], 0.0))
    spec.mark_segment(3, (0.0, 0.0), (0.0, height))
    spec.mark_segment(3, (p["width"], 0.0), (p["width"], height))
    spec.mark_circle(4, inner)
    spec.metadata = dict(
        heating_tags=[4],
        cooling_tags=[1, 2],
        top_tags=[1],
        bottom_tags=[2],
        ambient_temperature=p["room_temperature"],
        metric_goal="reduce_downward_loss",
        physical_assumption="constant water temperature, no return bends",
    )
    spec.validate()
    return spec
