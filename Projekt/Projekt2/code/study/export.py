"""Results export to JSON and LaTeX macros, docs/requirements-code.md 4.5."""

from __future__ import annotations

import json
import math
from decimal import ROUND_DOWN, Decimal
from pathlib import Path

import numpy as np

METHODS = ("LU", "Jacobi", "Gauss-Seidel", "CG")
CODES = {"LU": "Lu", "Jacobi": "Jac", "Gauss-Seidel": "Gs", "CG": "Cg"}
BASIC_METHODS = ("LU", "Jacobi", "Gauss-Seidel")
ITERATIVE = ("Jacobi", "Gauss-Seidel", "CG")
NOT_APPLICABLE = "nie dotyczy"
THIN_SPACE = "\\,"


def _group(digits: str) -> str:
    """Thin-space thousands for integers of five or more digits."""
    sign = "-" if digits.startswith("-") else ""
    digits = digits.lstrip("-")
    if len(digits) < 5:
        return sign + digits
    parts = []
    while digits:
        parts.append(digits[-3:])
        digits = digits[:-3]
    return sign + THIN_SPACE.join(reversed(parts))


def format_int(value: int) -> str:
    """Integer with thin-space thousands from five digits on."""
    return _group(str(int(value)))


def format_sig(value: float, digits: int = 3) -> str:
    """Fixed-point value with `digits` significant digits, decimal comma."""
    if value == 0:
        return "0"
    rounded = float(f"{value:.{digits - 1}e}")
    exponent = math.floor(math.log10(abs(rounded)))
    decimals = max(digits - 1 - exponent, 0)
    text = f"{rounded:.{decimals}f}"
    integer, _, fraction = text.partition(".")
    grouped = _group(integer)
    return grouped + ("," + fraction if fraction else "")


def format_plain(value: float) -> str:
    """Shortest exact decimal with a comma, for parameters such as 0,12."""
    return f"{value:g}".replace(".", ",")


def sci_parts(value: float, digits: int = 3) -> tuple[str, int]:
    """Mantissa text with a math comma and the decimal exponent."""
    mantissa, exponent = f"{value:.{digits - 1}e}".split("e")
    return mantissa.replace(".", "{,}"), int(exponent)


def sci_math(value: float, digits: int = 3) -> str:
    """Scientific notation without dollars, 1{,}23\\cdot10^{-9}."""
    if value == 0:
        return "0"
    mantissa, exponent = sci_parts(value, digits)
    if float(mantissa.replace("{,}", ".")) == 1.0:
        return f"10^{{{exponent}}}"
    return f"{mantissa}\\cdot10^{{{exponent}}}"


def format_sci(value: float | None, digits: int = 3) -> str:
    """Residuals and tolerances as $1{,}23\\cdot10^{-9}$ (docs 4.5)."""
    if value is None or not math.isfinite(value):
        return NOT_APPLICABLE
    return f"${sci_math(value, digits)}$"


def sci_truncated(value: float, digits: int = 3) -> str:
    """Mantissa cut toward zero to `digits` digits, never a bare power."""
    if value == 0:
        return "0"
    exact = Decimal(repr(float(abs(value))))  # the digits the JSON shows
    exponent = exact.adjusted()
    quantum = Decimal(1).scaleb(exponent - digits + 1)
    mantissa = exact.quantize(quantum, rounding=ROUND_DOWN).scaleb(-exponent)
    sign = "-" if value < 0 else ""
    text = f"{mantissa:.{digits - 1}f}".replace(".", "{,}")
    return f"{sign}{text}\\cdot10^{{{exponent}}}"


def format_residual(value: float | None, digits: int = 3) -> str:
    """Measured residual as $9{,}99\\cdot10^{-9}$, cut toward zero (docs 4.5).

    Truncation keeps a value that passed the check below the threshold in the
    printed form too, and a measured value never reads as a bare power of ten.
    """
    if value is None or not math.isfinite(value):
        return NOT_APPLICABLE
    return f"${sci_truncated(value, digits)}$"


def format_signed(value: float, digits: int = 3) -> str:
    """Three significant digits with a text minus for negative values."""
    text = format_sig(value, digits)
    return "\\textminus{}" + text[1:] if text.startswith("-") else text


def format_optional(value: float | None, digits: int = 3) -> str:
    """Three significant digits or 'nie dotyczy' (Projekt_2.pdf p. 4)."""
    return NOT_APPLICABLE if value is None else format_sig(value, digits)


def escape_latex(text: str) -> str:
    """Escapes the characters that LaTeX treats as special in text."""
    table = {
        "\\": "\\textbackslash{}", "&": "\\&", "%": "\\%", "$": "\\$",
        "#": "\\#", "_": "\\_", "{": "\\{", "}": "\\}", "~": "\\~{}",
        "^": "\\^{}", '"': "''",
    }
    return "".join(table.get(char, char) for char in text)


def ratio(numerator: float | None, denominator: float | None) -> float | None:
    """numerator / denominator, None when either part is missing."""
    if numerator is None or denominator is None or denominator == 0:
        return None
    return numerator / denominator


class Macros:
    """Ordered macro names with value and meaning, names are letters only."""

    def __init__(self) -> None:
        self.items: dict[str, tuple[str, str]] = {}

    def add(self, name: str, value: str, meaning: str) -> None:
        if not (name.isascii() and name.isalpha()):
            raise ValueError(f"macro name '{name}' must be letters only")
        if name in self.items:
            raise ValueError(f"macro name '{name}' is defined twice")
        self.items[name] = (value, meaning)

    def as_json(self) -> dict:
        return {
            f"\\res{name}": {"value": value, "meaning": meaning}
            for name, (value, meaning) in self.items.items()
        }

    def as_tex(self) -> str:
        return "".join(
            f"\\newcommand{{\\res{name}}}{{{value}}}\n"
            for name, (value, _) in self.items.items()
        )


def speedup(mesh: dict, method: str) -> float | None:
    """s = t_total,LU / t_method for successful runs only (sec. 5.3)."""
    runs = mesh["runs"]
    if not (runs["LU"]["successful"] and runs[method]["successful"]):
        return None
    if method == "LU":
        return 1.0
    return runs["LU"]["time_total"] / runs[method]["time_total"]


def mesh_macros(macros: Macros, meshes: list[dict], methods: tuple) -> None:
    """Per-mesh values: N, nnz, times, iterations, statuses, residuals."""
    for mesh in meshes:
        label = mesh["label"]
        if methods[0] == "LU":
            macros.add(f"NMesh{label}", format_int(mesh["n"]),
                       f"real N of mesh {label}")
            macros.add(f"NnzMesh{label}", format_int(mesh["nnz"]),
                       f"nnz of A on mesh {label}")
            macros.add(f"TargetMesh{label}", format_int(mesh["target_nodes"]),
                       f"target_nodes hint of mesh {label}")
            macros.add(f"BNormMesh{label}", format_sig(mesh["b_norm"]),
                       f"||b||_2 on mesh {label}")
            macros.add(
                f"ThresholdAbs{label}",
                format_sci(mesh["runs"]["LU"]["threshold"]),
                f"effective threshold max(atol, rtol ||b||_2) on mesh {label}",
            )
            macros.add(
                f"ThresholdRel{label}",
                format_sci(mesh["runs"]["LU"]["threshold"] / mesh["b_norm"]),
                f"effective threshold divided by ||b||_2 on mesh {label}",
            )
        for method in methods:
            code, run = CODES[method], mesh["runs"][method]
            tail = f"{code}{label}"
            what = f"{method} on mesh {label}"
            macros.add(f"TimeTotal{tail}", format_sig(run["time_total"]),
                       f"t_total in s, {what} (time to abort if failed)")
            macros.add(f"Status{tail}",
                       escape_latex(run["status"]), f"solver status, {what}")
            macros.add(f"Passed{tail}",
                       "tak" if run["residual_passed"] else "nie",
                       f"independent residual check passed, {what}")
            macros.add(
                f"FinalEta{tail}",
                format_residual(run["relative_residual"]),
                f"final relative residual of the original A, b, {what},"
                " mantissa truncated toward zero",
            )
            macros.add(f"Repeats{tail}", format_int(run["repeats"]),
                       f"timing repeats, {what}")
            value = speedup(mesh, method)
            macros.add(
                f"Speedup{tail}",
                "1" if method == "LU" and value else format_optional(value),
                f"s = t_total,LU / t_method, {what} (s_LU = 1)",
            )
            if method == "LU":
                macros.add(f"Setup{tail}", format_sig(run["time_setup"]),
                           f"t_setup in s, {what}")
                macros.add(f"Solve{tail}", format_sig(run["time_solve"]),
                           f"t_solve in s, {what}")
                macros.add(
                    f"TimeSumMedian{tail}",
                    format_sig(run["time_median_of_sums"]),
                    f"median of the per-repeat t_setup + t_solve, {what}",
                )
                macros.add(
                    f"SplitRatio{tail}",
                    format_sig(mesh["lu_split_ratio"]),
                    f"t_total,LU of the split timing / solve_system median,"
                    f" {what}",
                )
            else:
                macros.add(f"Iters{tail}", format_int(run["iterations"]),
                           f"iterations performed, {what}")


def ratio_macros(
    macros: Macros, meshes: list[dict], methods: tuple, with_pairs: bool
) -> None:
    """Derived ratios for the conclusions (slide 12 and 15)."""
    first, last = meshes[0], meshes[-1]
    a, d = first["label"], last["label"]
    if len(meshes) > 1 and methods[0] == "LU":
        macros.add(f"RatioN{d}{a}", format_sig(last["n"] / first["n"]),
                   f"N_{d} / N_{a}")
    if len(meshes) > 1:
        for method in methods:
            code = CODES[method]
            first_run, last_run = first["runs"][method], last["runs"][method]
            both = first_run["successful"] and last_run["successful"]
            macros.add(
                f"RatioTime{code}{d}{a}",
                format_optional(
                    ratio(last_run["time_total"], first_run["time_total"])
                    if both else None
                ),
                f"t_total {d} / {a}, {method}, successful runs only",
            )
            if method != "LU":
                macros.add(
                    f"RatioIters{code}{d}{a}",
                    format_optional(
                        ratio(last_run["iterations"], first_run["iterations"])
                        if both else None
                    ),
                    f"iterations {d} / {a}, {method}, successful runs only",
                )
    if with_pairs:
        for mesh in meshes:
            label = mesh["label"]
            jac, gs = mesh["runs"]["Jacobi"], mesh["runs"]["Gauss-Seidel"]
            both = jac["successful"] and gs["successful"]
            macros.add(
                f"RatioItersJacGs{label}",
                format_optional(
                    ratio(jac["iterations"], gs["iterations"]) if both
                    else None
                ),
                f"iterations Jacobi / Gauss-Seidel on mesh {label}",
            )
            macros.add(
                f"RatioTimeJacGs{label}",
                format_optional(
                    ratio(jac["time_total"], gs["time_total"]) if both
                    else None
                ),
                f"t_total Jacobi / Gauss-Seidel on mesh {label}",
            )


def cg_comparison_macros(macros: Macros, mesh: dict) -> None:
    """CG against Jacobi, Gauss-Seidel and LU on the largest mesh."""
    label = mesh["label"]
    cg = mesh["runs"]["CG"]
    for other in ("Jacobi", "Gauss-Seidel", "LU"):
        run = mesh["runs"][other]
        both = cg["successful"] and run["successful"]
        code = CODES[other]
        macros.add(
            f"CgTimeVs{code}{label}",
            format_optional(
                ratio(run["time_total"], cg["time_total"]) if both else None
            ),
            f"t_total {other} / t_total CG on mesh {label}",
        )
        if other != "LU":
            macros.add(
                f"CgItersVs{code}{label}",
                format_optional(
                    ratio(run["iterations"], cg["iterations"]) if both
                    else None
                ),
                f"iterations {other} / iterations CG on mesh {label}",
            )


def history_macros(macros: Macros, history: dict, methods: tuple) -> None:
    """D1 values, the first iteration that meets the threshold."""
    label = history["label"]
    for method in methods:
        run, code = history["runs"][method], CODES[method]
        what = f"{method}, history run on mesh {label}"
        first = run["first_below"]
        macros.add(f"DIter{code}{label}",
                   NOT_APPLICABLE if first is None else format_int(first),
                   f"first j with ||b - A x_j||_2 <= threshold, {what}")
        macros.add(f"DExecuted{code}{label}", format_int(run["iterations"]),
                   f"iterations of the history run, {what}")
        macros.add(f"DStatus{code}{label}", escape_latex(run["status"]),
                   f"status of the history run, {what}")
        macros.add(f"DIterEqual{code}{label}",
                   "tak" if run["iterations_equal"] else "nie",
                   f"history run iterations equal timing run, {what}")
        macros.add(f"DLastMatch{code}{label}",
                   "tak" if run["last_norm_matches"] else "nie",
                   f"last history norm equals checked residual norm within"
                   f" 1e-12 relative, {what}")


def basic_only_macros(macros: Macros, study: dict) -> None:
    """Run context and group A, carried by basic.tex."""
    context = study["context"]
    macros.add("Rtol", format_sci(context["rtol"]), "rtol of the stop rule")
    macros.add("Atol", format_sci(context["atol"]), "atol of the stop rule")
    macros.add("MaxIter", format_int(context["maxiter"]), "iteration limit")
    macros.add("RepeatsRegular", format_int(context["repeats"]),
               "repeats on the smaller meshes")
    macros.add("RepeatsLargest", format_int(context["repeats_largest"]),
               "repeats on the largest mesh")
    macros.add("RepeatsFailed", format_int(context["repeats_failed"]),
               "repeats of a run whose warm-up failed")
    macros.add("DivergenceFactor", format_sci(context["divergence_factor"]),
               "diverged when ||r|| > factor * max(||b||, 1)")
    macros.add("StagnationWindow", format_int(context["stagnation_window"]),
               "stagnation test block length in iterations")
    macros.add("StagnationMargin", format_sci(context["stagnation_margin"]),
               "relative improvement a block must reach to avoid stagnation")
    for key, name in (("python", "Python"), ("numpy", "Numpy"),
                      ("scipy", "Scipy"), ("matplotlib", "Matplotlib"),
                      ("gmsh", "Gmsh")):
        macros.add(f"Version{name}", escape_latex(context[key]),
                   f"{name} version")
    macros.add("Machine", escape_latex(context["machine"]),
               "processor, architecture and system of the run")
    macros.add("StudySeconds", format_sig(context["study_seconds"]),
               "wall time in s of the whole study with maps, charts and one"
               " export pass, the final write of the files is not included")
    group = study["group_a"]
    param = group["changed_parameter"]
    start, own = group["start"], group["own"]
    gain = group["gain"]
    limits = group["temperature_limits"]
    macros.add("AParamName", escape_latex(param["name"]),
               "geometry parameter changed in the own variant")
    macros.add("AParamStart", format_plain(param["start"]),
               "start value of the changed parameter in m")
    macros.add("AParamOwn", format_plain(param["own"]),
               "own value of the changed parameter in m")
    macros.add("AHeatLossStart", format_sig(start["heat_loss_per_length"]),
               "heat loss per length W/m, start variant")
    macros.add("AHeatLossOwn", format_sig(own["heat_loss_per_length"]),
               "heat loss per length W/m, own variant")
    macros.add("AMinTempStart",
               format_signed(start["min_inside_surface_temperature"]),
               "minimum inside surface temperature in C, start variant")
    macros.add("AMinTempOwn",
               format_signed(own["min_inside_surface_temperature"]),
               "minimum inside surface temperature in C, own variant")
    macros.add("AGainHeatLoss", format_signed(-gain["heat_loss_per_length"]),
               "heat loss reduction start - own in W/m, positive is better")
    macros.add("AGainHeatLossPct",
               format_signed(-gain["heat_loss_relative_percent"]),
               "heat loss reduction in percent of the start value")
    macros.add("AGainMinTemp",
               format_signed(gain["min_inside_surface_temperature"]),
               "rise of the minimum inside temperature own - start in K")
    macros.add("ANMapStart", format_int(start["n"]),
               "N of the start variant map mesh")
    macros.add("ANMapOwn", format_int(own["n"]),
               "N of the own variant map mesh")
    macros.add("ATempMin", format_signed(limits[0]),
               "lower limit of the shared temperature scale in C")
    macros.add("ATempMax", format_signed(limits[1]),
               "upper limit of the shared temperature scale in C")
    macros.add("DEps", format_sci(study["history"]["eps"]),
               "threshold of D1 as a relative residual")
    macros.add("AbortNote", "$^{\\dagger}$ czas do przerwania obliczeń",
               "footnote text for times of failed runs")


def build_macros(study: dict) -> tuple[Macros, Macros]:
    """Macros of basic.tex (LU, Jacobi, Gauss-Seidel) and of cg.tex."""
    meshes, history = study["meshes"], study["history"]
    basic, cg = Macros(), Macros()
    basic_only_macros(basic, study)
    mesh_macros(basic, meshes, BASIC_METHODS)
    mesh_macros(cg, meshes, ("CG",))
    ratio_macros(basic, meshes, BASIC_METHODS, with_pairs=True)
    ratio_macros(cg, meshes, ("CG",), with_pairs=False)
    history_macros(basic, history, ("Jacobi", "Gauss-Seidel"))
    history_macros(cg, history, ("CG",))
    cg_comparison_macros(cg, meshes[-1])
    return basic, cg


def _time_cell(run: dict) -> str:
    """Time of a run, with the dagger when it is a time to abort."""
    text = format_sig(run["time_total"])
    return text if run["successful"] else text + "$^{\\dagger}$"


def _table(spec: str, header: list[str], rows: list[list[str]]) -> str:
    lines = [
        "\\begingroup\\footnotesize",
        "\\setlength{\\tabcolsep}{2.5pt}",
        f"\\begin{{tabular}}{{@{{}}{spec}@{{}}}}",
        "\\toprule",
        *header,
        "\\midrule",
        *(" & ".join(row) + " \\\\" for row in rows),
        "\\bottomrule",
        "\\end{tabular}",
        "\\endgroup",
    ]
    return "\n".join(lines) + "\n"


def table_b1(meshes: list[dict]) -> str:
    """Table of times and speed-ups, columns as in docs 3.6."""
    rows = []
    for mesh in meshes:
        lu = mesh["runs"]["LU"]
        row = [format_int(mesh["n"]), format_int(mesh["nnz"]),
               format_sig(lu["time_setup"]), format_sig(lu["time_solve"]),
               _time_cell(lu)]
        for method in ("Jacobi", "Gauss-Seidel"):
            run = mesh["runs"][method]
            row += [_time_cell(run), format_optional(speedup(mesh, method)),
                    escape_latex(run["status"])]
        rows.append(row)
    time = "$t_{\\mathrm{total}}$"
    header = [
        "& & \\multicolumn{3}{c}{LU} & \\multicolumn{3}{c}{Jacobi}"
        " & \\multicolumn{3}{c}{Gauss-Seidel} \\\\",
        "\\cmidrule(lr){3-5}\\cmidrule(lr){6-8}\\cmidrule(lr){9-11}",
        f"$N$ & nnz & $t_{{\\mathrm{{setup}}}}$"
        f" & $t_{{\\mathrm{{solve}}}}$ & {time} & {time} & $s$ & status"
        f" & {time} & $s$ & status \\\\",
    ]
    return _table("rrrrrrrlrrl", header, rows)


def table_cg(meshes: list[dict]) -> str:
    """CG effectiveness per mesh, docs 1.2 (track 6.1, requirement 1)."""
    rows = []
    for mesh in meshes:
        cg = mesh["runs"]["CG"]
        rows.append([
            format_int(mesh["n"]), format_int(mesh["nnz"]),
            format_int(cg["iterations"]), _time_cell(cg),
            format_optional(speedup(mesh, "CG")),
            format_residual(cg["relative_residual"]),
            escape_latex(cg["status"]),
        ])
    header = [
        "$N$ & nnz & iteracje & $t_{\\mathrm{total}}$ & $s$"
        " & $\\eta$ końcowe & status \\\\",
    ]
    return _table("rrrrrrl", header, rows)


def clean(value):
    """Python types for JSON, non-finite floats become None."""
    if isinstance(value, dict):
        return {str(key): clean(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean(item) for item in value]
    if isinstance(value, np.ndarray):
        return clean(value.tolist())
    if isinstance(value, (np.integer, np.bool_)):
        return value.item()
    if isinstance(value, (float, np.floating)):
        return float(value) if math.isfinite(value) else None
    return value


def dump_json(data: dict) -> str:
    """JSON with indent 2, residual histories on one line each."""
    compact: dict[str, str] = {}

    def lift(node):
        if isinstance(node, dict):
            result = {}
            for key, item in node.items():
                if key == "history" and isinstance(item, list):
                    token = f"@@HISTORY{len(compact)}@@"
                    compact[token] = json.dumps(item, separators=(",", ":"))
                    result[key] = token
                else:
                    result[key] = lift(item)
            return result
        if isinstance(node, list):
            return [lift(item) for item in node]
        return node

    text = json.dumps(
        lift(clean(data)), ensure_ascii=False, indent=2, allow_nan=False
    )
    for token, replacement in compact.items():
        text = text.replace(f'"{token}"', replacement)
    return text + "\n"


def write_results(study: dict, results_dir: Path) -> list[Path]:
    """Writes basic.json/.tex, cg.json/.tex, table_b1.tex, table_cg.tex."""
    results_dir.mkdir(parents=True, exist_ok=True)
    basic, cg = build_macros(study)
    meshes, history = study["meshes"], study["history"]
    shared = {"mode": study["mode"], "context": study["context"]}
    cg_runs = [
        {key: value for key, value in mesh.items() if key != "runs"}
        | {"runs": {"CG": mesh["runs"]["CG"]}}
        for mesh in meshes
    ]
    basic_runs = [
        mesh | {"runs": {m: mesh["runs"][m] for m in BASIC_METHODS}}
        for mesh in meshes
    ]
    documents = {
        "basic": shared | {
            "meshes": basic_runs,
            "history": {
                "label": history["label"], "n": history["n"],
                "eps": history["eps"],
                "runs": {m: history["runs"][m]
                         for m in ("Jacobi", "Gauss-Seidel")},
            },
            "group_a": study["group_a"],
            "macros": basic.as_json(),
        },
        "cg": shared | {
            "meshes": cg_runs,
            "history": {
                "label": history["label"], "n": history["n"],
                "eps": history["eps"],
                "runs": {"CG": history["runs"]["CG"]},
            },
            "macros": cg.as_json(),
        },
    }
    paths = []
    for name, document in documents.items():
        paths.append(results_dir / f"{name}.json")
        paths[-1].write_text(dump_json(document), encoding="utf-8")
    return paths + write_tex(study, results_dir)


def write_tex(study: dict, results_dir: Path) -> list[Path]:
    """Writes basic.tex, cg.tex, table_b1.tex and table_cg.tex only."""
    results_dir.mkdir(parents=True, exist_ok=True)
    basic, cg = build_macros(study)
    meshes = study["meshes"]
    files = {
        "basic.tex": basic.as_tex(),
        "cg.tex": cg.as_tex(),
        "table_b1.tex": table_b1(meshes),
        "table_cg.tex": table_cg(meshes),
    }
    paths = []
    for name, text in files.items():
        paths.append(results_dir / name)
        paths[-1].write_text(text, encoding="utf-8")
    return paths


def load_study(results_dir: Path) -> dict:
    """Rebuilds the study data from basic.json and cg.json.

    Used by --export-only and --charts-only.
    """
    basic = json.loads((results_dir / "basic.json").read_text("utf-8"))
    cg = json.loads((results_dir / "cg.json").read_text("utf-8"))
    meshes = []
    for mesh, cg_mesh in zip(basic["meshes"], cg["meshes"]):
        runs = mesh["runs"] | cg_mesh["runs"]
        meshes.append(mesh | {"runs": {m: runs[m] for m in METHODS}})
    history = basic["history"] | {
        "runs": basic["history"]["runs"] | cg["history"]["runs"]
    }
    return {
        "mode": basic["mode"],
        "context": basic["context"],
        "meshes": meshes,
        "history": history,
        "group_a": basic["group_a"],
    }
