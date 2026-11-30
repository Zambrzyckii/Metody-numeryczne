"""
Dwa pełne ogniwa we wypełniaczu, z niezmienioną mocą i warunkami otoczenia.
"""

from math import pi
from fem.data import BoundaryCondition
from fem.geometry import Circle, GeometrySpec, validate_circles
from .common import mark_rectangle, parameters, positive


def build(**overrides) -> GeometrySpec:
    p = parameters(
        dict(
            width=0.100,
            height=0.050,
            depth=0.065,
            radius=0.009,
            centers=((0.045, 0.025), (0.070, 0.025)),
            cell_power=0.5,
            cell_conductivity=1.0,
            filler_conductivity=0.2,
            coefficient=100.0,
            coolant=25.0,
        ),
        overrides,
    )
    positive(
        **{
            k: p[k]
            for k in (
                "width",
                "height",
                "depth",
                "radius",
                "cell_power",
                "coefficient",
            )
        }
    )
    circles = tuple(
        Circle(tuple(center), p["radius"]) for center in p["centers"]
    )
    if not circles:
        raise ValueError("Moduł wymaga co najmniej jednego pełnego ogniwa.")
    validate_circles(circles, p["width"], p["height"])
    spec = GeometrySpec("battery_1", "start", p["depth"], parameters=p)
    spec.add_material(1, "filler", p["filler_conductivity"])
    spec.add_rectangle(1, 0.0, 0.0, p["width"], p["height"], circles)
    powers = {}
    for region_id, circle in enumerate(circles, 2):
        spec.add_material(
            region_id,
            f"cell_{region_id-1}",
            p["cell_conductivity"],
            p["cell_power"] / (pi * circle.radius**2 * p["depth"]),
        )
        spec.add_circle_region(region_id, circle)
        powers[region_id] = p["cell_power"]
    spec.add_boundary(
        1,
        "left_cooling",
        BoundaryCondition(
            "robin", coefficient=p["coefficient"], ambient=p["coolant"]
        ),
    )
    spec.add_boundary(
        2,
        "right_cooling",
        BoundaryCondition(
            "robin", coefficient=p["coefficient"], ambient=p["coolant"]
        ),
    )
    spec.add_boundary(3, "insulated", BoundaryCondition("neumann"))
    mark_rectangle(spec, p["width"], p["height"], 3, 2, 3, 1)
    spec.metadata = dict(
        heating_tags=[],
        cooling_tags=[1, 2],
        cell_region_ids=list(powers),
        source_powers=powers,
        prescribed_power=len(circles) * p["cell_power"],
        ambient_temperature=p["coolant"],
        metric_goal="lower_cell_maximum_temperature",
        physical_assumption=(
            "isotropic effective conductivity, no electrochemistry"
        ),
    )
    spec.validate()
    return spec
