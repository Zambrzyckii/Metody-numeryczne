"""Wielkości fizyczne, bilans i interpolacja P1, niezależne od rysowania."""

from __future__ import annotations
import numpy as np
from fem.assembly import LinearSystem, element_geometry


def temperature_at(
    system: LinearSystem, x: np.ndarray, point: tuple[float, float]
) -> float:
    """
    Interpoluje na trójkącie zawierającym punkt. Odrzuca punkty w otworze/poza
    domeną.
    """
    p = np.asarray(point, dtype=float)
    if p.shape != (2,) or not np.all(np.isfinite(p)):
        raise ValueError("Punkt pomiaru musi mieć dwie skończone współrzędne.")
    nodes = system.mesh.points[system.mesh.triangles]
    _, gradients = element_geometry(system.mesh)
    weights = np.einsum("eik,ek->ei", gradients, p - nodes[:, 0])
    weights[:, 0] += 1
    candidates = np.flatnonzero(
        np.all(weights >= -1e-10, axis=1) & np.all(weights <= 1 + 1e-10, axis=1)
    )
    if len(candidates) == 0:
        raise ValueError("Punkt nie leży w materiale modelowanej struktury.")
    element = candidates[0]
    return float(
        weights[element] @ system.restore(x)[system.mesh.triangles[element]]
    )


def analyze(system: LinearSystem, x: np.ndarray) -> dict:
    """Miary temperatury i strumieni z jednostkami oraz bilans energii."""
    mesh = system.mesh
    T = system.restore(x)
    areas, gradients = element_geometry(mesh)
    element_T = T[mesh.triangles]
    gradient = np.einsum("ei,eik->ek", element_T, gradients)
    k = np.array(
        [mesh.materials[int(tag)].conductivity for tag in mesh.region_ids]
    )
    flux = -k[:, None] * gradient
    boundary = {}
    robin_out = neumann_out = 0.0
    for tag, bc in mesh.boundaries.items():
        edges = mesh.boundary_edges[mesh.boundary_tags == tag]
        length = np.linalg.norm(
            mesh.points[edges[:, 1]] - mesh.points[edges[:, 0]], axis=1
        )
        edge_mean = T[edges].mean(axis=1)
        total = float(length.sum())
        if total == 0:
            continue
        average = float(length @ edge_mean / total)
        power = None
        if bc.kind == "robin":
            power = float(
                mesh.depth
                * bc.coefficient
                * (length @ (edge_mean - bc.ambient))
            )
            robin_out += power
        elif bc.kind == "neumann":
            power = float(mesh.depth * bc.value * total)
            neumann_out += power
        boundary[mesh.boundary_names[tag]] = {
            "tag": tag,
            "kind": bc.kind,
            "length_m": total,
            "mean_temperature_C": average,
            "min_temperature_C": float(T[edges].min()),
            "max_temperature_C": float(T[edges].max()),
            "spread_K": float(np.ptp(T[edges])),
            "outward_power_W": power,
            "outward_power_per_length_W_m": (
                None if power is None else power / mesh.depth
            ),
        }
    source_power = float(
        mesh.depth
        * np.sum(
            areas
            * np.array([mesh.sources.get(int(t), 0) for t in mesh.region_ids])
        )
    )
    reaction = system.K @ T - system.F
    dirichlet_in = float(reaction[system.dirichlet_dofs].sum())
    balance = source_power + dirichlet_in - neumann_out - robin_out
    scale = (
        abs(source_power)
        + float(np.abs(reaction[system.dirichlet_dofs]).sum())
        + sum(abs(v["outward_power_W"] or 0.0) for v in boundary.values())
    )
    region = {}
    for tag in np.unique(mesh.region_ids):
        mask = mesh.region_ids == tag
        region[mesh.region_names[int(tag)]] = {
            "area_m2": float(areas[mask].sum()),
            "mean_temperature_C": float(
                areas[mask] @ element_T[mask].mean(axis=1) / areas[mask].sum()
            ),
            "max_temperature_C": float(element_T[mask].max()),
        }
    return {
        "min_temperature_C": float(T.min()),
        "max_temperature_C": float(T.max()),
        "mean_temperature_C": float(
            areas @ element_T.mean(axis=1) / areas.sum()
        ),
        "source_power_W": source_power,
        "dirichlet_inward_power_W": dirichlet_in,
        "dirichlet_inflow_W": float(
            np.maximum(reaction[system.dirichlet_dofs], 0).sum()
        ),
        "dirichlet_outflow_W": float(
            -np.minimum(reaction[system.dirichlet_dofs], 0).sum()
        ),
        "neumann_outward_power_W": neumann_out,
        "robin_outward_power_W": robin_out,
        "energy_balance_W": balance,
        "energy_balance_relative": abs(balance) / scale if scale else 0.0,
        "boundaries": boundary,
        "regions": region,
        "max_flux_W_m2": float(np.linalg.norm(flux, axis=1).max()),
    }


def objective_metrics(
    system: LinearSystem, x: np.ndarray, *, physical: dict | None = None
) -> dict:
    """Zwraca nazwane cele właściwe dla rodziny, z jednostką i kierunkiem
    poprawy.

    Wartości pochodzą z tych samych dyskretnych pól i całek co analyze.
    Kierunek opisuje cel dydaktyczny, nie ocenę bezpieczeństwa realnego
    urządzenia.
    """
    result = analyze(system, x) if physical is None else physical
    mesh = system.mesh
    name = system.metadata.get("structure", mesh.metadata.get("name"))
    metadata = mesh.metadata

    def group(tags: list[int]) -> dict:
        selected = [
            result["boundaries"][mesh.boundary_names[int(tag)]] for tag in tags
        ]
        if not selected:
            raise ValueError(
                "Brak oznaczonych brzegów potrzebnych do miary cieplnej."
            )
        length = sum(item["length_m"] for item in selected)
        minimum = min(item["min_temperature_C"] for item in selected)
        maximum = max(item["max_temperature_C"] for item in selected)
        return {
            "mean": (
                sum(
                    item["mean_temperature_C"] * item["length_m"]
                    for item in selected
                )
                / length
            ),
            "min": minimum,
            "max": maximum,
            "spread": maximum - minimum,
            "power": sum(item["outward_power_W"] or 0.0 for item in selected),
        }

    def metric(value: float, unit: str, direction: str) -> dict:
        if not np.isfinite(value):
            raise ValueError("Miara cieplna nie jest liczbą skończoną.")
        return {"value": float(value), "unit": unit, "direction": direction}

    if name == "mold_1":
        surface = group(metadata["heating_tags"])
        return {
            "max_working_surface_temperature": metric(
                surface["max"], "°C", "lower"
            ),
            "working_surface_temperature_spread": metric(
                surface["spread"], "K", "lower"
            ),
        }
    if name == "cold_plate_1":
        surface = group(metadata["heating_tags"])
        return {
            "mean_heated_surface_temperature": metric(
                surface["mean"], "°C", "lower"
            ),
            "max_heated_surface_temperature": metric(
                surface["max"], "°C", "lower"
            ),
        }
    if name == "heatsink_1":
        surface = group(metadata["heating_tags"])
        ambient = {
            mesh.boundaries[int(tag)].ambient
            for tag in metadata["cooling_tags"]
            if mesh.boundaries[int(tag)].kind == "robin"
        }
        if len(ambient) != 1 or surface["power"] >= 0:
            raise ValueError(
                "Opór radiatora wymaga dodatniej mocy dopływającej i jednej"
                " temperatury otoczenia."
            )
        resistance = (surface["mean"] - next(iter(ambient))) / (
            -surface["power"]
        )
        return {"thermal_resistance": metric(resistance, "K/W", "lower")}
    if name == "battery_1":
        cells = [
            result["regions"][mesh.region_names[int(tag)]]
            for tag in metadata["cell_region_ids"]
        ]
        return {
            "max_cell_temperature": metric(
                max(cell["max_temperature_C"] for cell in cells), "°C", "lower"
            ),
            "cell_mean_temperature_spread": metric(
                np.ptp([cell["mean_temperature_C"] for cell in cells]),
                "K",
                "lower",
            ),
        }
    if name == "floor_1":
        top = group(metadata["top_tags"])
        bottom = group(metadata["bottom_tags"])
        return {
            "upward_heat_power": metric(top["power"], "W", "higher"),
            "downward_heat_loss": metric(bottom["power"], "W", "lower"),
            "floor_surface_temperature_spread": metric(
                top["spread"], "K", "lower"
            ),
        }
    if name == "bridge_1":
        inside = group(metadata["inside_tags"])
        outside = group(metadata["outside_tags"])
        return {
            "heat_loss_per_length": metric(
                outside["power"] / mesh.depth, "W/m", "lower"
            ),
            "min_inside_surface_temperature": metric(
                inside["min"], "°C", "higher"
            ),
        }
    # Własny problem nadal ma ogólne miary z analyze i odczyt temperature_at.
    return {}
