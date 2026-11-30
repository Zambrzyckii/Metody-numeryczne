"""Ściana z wieńcem. Wariant startowy ma lokalnie cieńszą izolację."""

from fem.data import BoundaryCondition
from fem.geometry import GeometrySpec
from .common import parameters, positive


def build(**overrides) -> GeometrySpec:
    p = parameters(
        dict(
            height=1.0,
            wall_width=0.240,
            insulation_width=0.120,
            beam_insulation_width=0.020,
            beam_height=0.200,
            depth=1.0,
            masonry_conductivity=0.6,
            concrete_conductivity=1.8,
            insulation_conductivity=0.04,
            inside_coefficient=8.0,
            outside_coefficient=25.0,
            inside_temperature=20.0,
            outside_temperature=0.0,
        ),
        overrides,
    )
    positive(
        **{
            k: p[k]
            for k in (
                "height",
                "wall_width",
                "insulation_width",
                "beam_insulation_width",
                "beam_height",
                "depth",
                "inside_coefficient",
                "outside_coefficient",
            )
        }
    )
    if (
        p["beam_height"] >= p["height"]
        or p["beam_insulation_width"] > p["insulation_width"]
    ):
        raise ValueError(
            "Wieniec musi być niższy od domeny, a jego izolacja nie grubsza od"
            " pozostałej."
        )
    wall = p["wall_width"]
    full = wall + p["insulation_width"]
    weak = wall + p["beam_insulation_width"]
    low = (p["height"] - p["beam_height"]) / 2
    high = low + p["beam_height"]
    spec = GeometrySpec("bridge_1", "start", p["depth"], parameters=p)
    for rid, name in ((1, "masonry"), (2, "concrete"), (3, "insulation")):
        spec.add_material(rid, name, p[f"{name}_conductivity"])
    for ymin, ymax, rid, outer in (
        (0.0, low, 1, full),
        (low, high, 2, weak),
        (high, p["height"], 1, full),
    ):
        spec.add_rectangle(rid, 0.0, ymin, wall, ymax - ymin)
        spec.add_rectangle(3, wall, ymin, outer - wall, ymax - ymin)
    spec.add_boundary(
        1,
        "inside",
        BoundaryCondition(
            "robin",
            coefficient=p["inside_coefficient"],
            ambient=p["inside_temperature"],
        ),
    )
    spec.add_boundary(
        2,
        "outside",
        BoundaryCondition(
            "robin",
            coefficient=p["outside_coefficient"],
            ambient=p["outside_temperature"],
        ),
    )
    spec.add_boundary(3, "insulated_cut", BoundaryCondition("neumann"))
    spec.mark_segment(1, (0.0, 0.0), (0.0, p["height"]))
    spec.mark_segment(3, (0.0, 0.0), (full, 0.0))
    spec.mark_segment(3, (0.0, p["height"]), (full, p["height"]))
    for a, b in (
        ((full, 0.0), (full, low)),
        ((weak, low), (weak, high)),
        ((full, high), (full, p["height"])),
    ):
        spec.mark_segment(2, a, b)
    if weak < full:
        spec.mark_segment(2, (weak, low), (full, low))
        spec.mark_segment(2, (weak, high), (full, high))
    spec.metadata = dict(
        heating_tags=[1],
        cooling_tags=[2],
        inside_tags=[1],
        outside_tags=[2],
        ambient_temperature=p["outside_temperature"],
        metric_goal="reduce_heat_loss",
        physical_assumption="continuous linear beam, no point fastener",
    )
    spec.validate()
    return spec
