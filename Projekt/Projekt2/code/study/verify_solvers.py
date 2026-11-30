"""Independent check of LU, Jacobi, Gauss-Seidel and CG (brief 4.8).

Run from any directory. The exit code is 0 when every check passes.
The dense reference (numpy.linalg.solve on A.toarray()) is used only here.
"""

import sys
from pathlib import Path
from time import perf_counter

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np  # noqa: E402
from scipy import sparse  # noqa: E402

from config import ATOL, MAXITER, RTOL  # noqa: E402
from postprocessing.solution import solve_system  # noqa: E402
from solvers import (  # noqa: E402
    solve_cg,
    solve_gauss_seidel,
    solve_jacobi,
    solve_lu,
)
from solvers.gauss_seidel import _factorize_lower  # noqa: E402
from system import BuiltSystem, build_system  # noqa: E402

SMALL_TARGET_NODES = 150  # gives N of about 150, the real N is printed
MESH_STRUCTURE = "bridge_1_start"
MESH_TARGET_NODES = 500
DENSE_TOLERANCE = 1e-6
FORMULA_TOLERANCE = 1e-12

METHODS = {
    "LU": solve_lu,
    "Jacobi": solve_jacobi,
    "Gauss-Seidel": solve_gauss_seidel,
    "CG": solve_cg,
}
failures: list[str] = []


def check(name: str, passed: bool, detail: str = "") -> None:
    """Prints one PASS or FAIL line and remembers the failures."""
    print(f"{'PASS' if passed else 'FAIL'}  {name}  {detail}".rstrip())
    if not passed:
        failures.append(name)


def jacobi_reference(
    A: sparse.csr_matrix, b: np.ndarray, x: np.ndarray
) -> np.ndarray:
    """Componentwise x_i = (b_i - sum_{l != i} a_il x_l) / a_ii."""
    new = np.empty_like(x)
    for i in range(len(b)):
        total, diagonal = 0.0, 0.0
        for k in range(A.indptr[i], A.indptr[i + 1]):
            column = A.indices[k]
            if column == i:
                diagonal += A.data[k]
            else:
                total += A.data[k] * x[column]
        new[i] = (b[i] - total) / diagonal
    return new


def gauss_seidel_reference(
    A: sparse.csr_matrix, b: np.ndarray, x: np.ndarray
) -> np.ndarray:
    """One forward sweep in natural order, new values used at once."""
    new = x.copy()
    for i in range(len(b)):
        total, diagonal = 0.0, 0.0
        for k in range(A.indptr[i], A.indptr[i + 1]):
            column = A.indices[k]
            if column == i:
                diagonal += A.data[k]
            else:
                total += A.data[k] * new[column]
        new[i] = (b[i] - total) / diagonal
    return new


def relative_difference(a: np.ndarray, b: np.ndarray) -> float:
    """||a - b||_2 / ||b||_2."""
    return float(np.linalg.norm(a - b) / np.linalg.norm(b))


def unsorted_csc(A: sparse.spmatrix) -> sparse.csc_matrix:
    """CSC copy with reversed row order in every column (splu sorts it)."""
    csc = A.tocsc(copy=True)
    for column in range(csc.shape[1]):
        start, stop = csc.indptr[column], csc.indptr[column + 1]
        csc.indices[start:stop] = csc.indices[start:stop][::-1].copy()
        csc.data[start:stop] = csc.data[start:stop][::-1].copy()
    csc.has_sorted_indices = False
    return csc


def tiny_system() -> tuple[sparse.csr_matrix, np.ndarray]:
    """Sparse 8 x 8 matrix with a non-symmetric pattern and a full diagonal."""
    rng = np.random.default_rng(1)
    A = sparse.random(8, 8, density=0.35, random_state=rng, format="lil")
    A.setdiag(4.0 + rng.random(8))
    return A.tocsr(), rng.standard_normal(8)


def check_against_dense(A: sparse.csr_matrix, b: np.ndarray) -> None:
    """Brief 4.8, first row: status, residual check and dense reference."""
    reference = np.linalg.solve(A.toarray(), b)
    print(f"cond(A) = {np.linalg.cond(A.toarray()):.3g} (dense, this script)")
    for name, solver in METHODS.items():
        checked = solve_system(
            A, b, solver, rtol=RTOL, atol=ATOL, maxiter=MAXITER
        )
        difference = relative_difference(checked.result.x, reference)
        check(
            f"{name}: converged, residual_passed, x within 1e-6 of dense",
            checked.successful and difference <= DENSE_TOLERANCE,
            f"status={checked.result.status}"
            f" iterations={checked.result.iterations}"
            f" passed={checked.residual_passed} diff={difference:.2e}",
        )


def check_update_formulas(A: sparse.csr_matrix, b: np.ndarray) -> None:
    """One vectorised step against the componentwise formula."""
    rng = np.random.default_rng(2)
    tiny_A, tiny_b = tiny_system()
    cases = {"FEM": (A, b), "tiny": (tiny_A, tiny_b)}
    for label, (matrix, rhs) in cases.items():
        x0 = rng.standard_normal(len(rhs))
        jacobi = solve_jacobi(
            matrix, rhs, rtol=0.0, atol=0.0, maxiter=1, x0=x0
        )
        difference = relative_difference(
            jacobi.x, jacobi_reference(matrix.tocsr(), rhs, x0)
        )
        check(
            f"Jacobi vectorised equals componentwise ({label})",
            jacobi.iterations == 1 and difference <= FORMULA_TOLERANCE,
            f"diff={difference:.2e}",
        )
        sweep = solve_gauss_seidel(
            matrix, rhs, rtol=0.0, atol=0.0, maxiter=1, x0=x0
        )
        difference = relative_difference(
            sweep.x, gauss_seidel_reference(matrix.tocsr(), rhs, x0)
        )
        check(
            f"Gauss-Seidel sweep equals reference loop ({label})",
            sweep.iterations == 1 and difference <= FORMULA_TOLERANCE,
            f"diff={difference:.2e}",
        )


def check_lower_factor(A: sparse.csr_matrix, b: np.ndarray) -> None:
    """The natural-order LU of L has identity permutations (no pivoting)."""
    lower = sparse.tril(A, format="csr")
    factor = _factorize_lower(lower)
    identity = np.arange(len(b))
    check(
        "Gauss-Seidel: perm_r and perm_c of lu_L are the identity",
        np.array_equal(factor.perm_r, identity)
        and np.array_equal(factor.perm_c, identity),
    )
    rhs = np.random.default_rng(4).standard_normal(len(b))
    difference = relative_difference(
        factor.solve(rhs), np.linalg.solve(lower.toarray(), rhs)
    )
    check(
        "Gauss-Seidel: lu_L.solve equals dense forward substitution",
        difference <= FORMULA_TOLERANCE,
        f"diff={difference:.2e}",
    )


def check_history_and_inputs(A: sparse.csr_matrix, b: np.ndarray) -> None:
    """Inputs unchanged, history only on request and consistent."""
    for name, solver in METHODS.items():
        csc = unsorted_csc(A)
        arrays = [A.data, A.indices, A.indptr, b, csc.data, csc.indices]
        before = [array.copy() for array in arrays]
        x0 = np.random.default_rng(3).standard_normal(len(b))
        x0_before = x0.copy()
        solver(A, b, x0=x0)
        solver(csc, b)
        unchanged = np.array_equal(x0, x0_before) and all(
            np.array_equal(array, saved)
            for array, saved in zip(arrays, before)
        )
        check(f"{name}: A, b, x0 unchanged", unchanged)

        plain = solve_system(A, b, solver, maxiter=MAXITER)
        recorded = solve_system(
            A, b, solver, maxiter=MAXITER, record_history=True
        )
        check(
            f"{name}: empty history without record_history",
            plain.result.history == [],
        )
        if name == "LU":
            check(
                "LU: iterations None, empty history",
                recorded.result.iterations is None
                and recorded.result.history == [],
            )
            continue
        history = recorded.result.history
        steps = [entry[0] for entry in history]
        last_difference = abs(history[-1][1] - recorded.residual_norm)
        check(
            f"{name}: history run equals timing run, history consistent",
            recorded.result.iterations == plain.result.iterations
            and steps == list(range(recorded.result.iterations + 1))
            and last_difference <= 1e-12 * recorded.residual_norm,
            f"iterations={recorded.result.iterations}"
            f" last_diff={last_difference:.2e}",
        )


def check_statuses(A: sparse.csr_matrix, b: np.ndarray) -> None:
    """Each of the five statuses on a system built to produce it."""
    zero_b = solve_system(
        A, np.zeros_like(b), solve_jacobi, record_history=True
    )
    check(
        "b = 0: converged at iteration 0",
        zero_b.result.status == "converged"
        and zero_b.result.iterations == 0
        and zero_b.residual_passed,
    )
    capped = {
        name: solver(A, b, maxiter=3)
        for name, solver in METHODS.items()
        if name != "LU"
    }
    check(
        "iteration limit gives max_iter with iterations = maxiter",
        all(r.status == "max_iter" and r.iterations == 3
            for r in capped.values()),
    )
    growing = sparse.csr_matrix(np.array([[1.0, 2.0], [2.0, 1.0]]))
    ones = np.ones(2)
    for name in ("Jacobi", "Gauss-Seidel"):
        # solve_system raises ValueError on a non-finite history entry.
        checked = solve_system(
            growing, ones, METHODS[name], maxiter=MAXITER,
            record_history=True,
        )
        check(
            f"{name}: divergence detected before overflow",
            checked.result.status == "diverged"
            and np.isfinite(checked.residual_norm),
            f"iterations={checked.result.iterations}",
        )
    singular_diag = sparse.csr_matrix(np.array([[0.0, 1.0], [1.0, 1.0]]))
    for name in ("Jacobi", "Gauss-Seidel"):
        result = solve_system(
            singular_diag, ones, METHODS[name]
        ).result
        check(f"{name}: zero diagonal gives breakdown",
              result.status == "breakdown")
    singular = sparse.csr_matrix(np.ones((2, 2)))
    check(
        "LU: singular matrix gives breakdown",
        solve_system(singular, ones, solve_lu).result.status == "breakdown",
    )
    tiny_A, tiny_b = tiny_system()
    for name in ("Jacobi", "Gauss-Seidel"):
        checked = solve_system(
            tiny_A, tiny_b, METHODS[name], rtol=0.0, atol=1e-30,
            maxiter=MAXITER,
        )
        check(
            f"{name}: round-off plateau gives stagnated",
            checked.result.status == "stagnated",
            f"iterations={checked.result.iterations}"
            f" residual={checked.residual_norm:.2e}",
        )
    for name, solver in METHODS.items():
        checked = solve_system(
            A, b, solver, solver_dtype="float32", rtol=1e-4, atol=1e-6
        )
        check(
            f"{name}: float32 run returns float32 x",
            checked.result.x.dtype == np.float32,
            f"status={checked.result.status}"
            f" passed={checked.residual_passed}",
        )


def check_cg(A: sparse.csr_matrix, b: np.ndarray) -> None:
    """CG edge cases of the wrapper, installed SciPy 1.18.1 (brief 1.8.2)."""
    limit = solve_cg(A, b, maxiter=0)
    check(
        "CG: maxiter = 0 is max_iter, not converged",
        limit.status == "max_iter" and limit.iterations == 0,
        f"status={limit.status}",
    )
    zero = solve_cg(A, np.zeros_like(b), record_history=True)
    check(
        "CG: b = 0 converged at iteration 0 with history [(0, 0)]",
        zero.status == "converged"
        and zero.iterations == 0
        and zero.history == [(0, 0.0)],
    )
    exact = np.linalg.solve(A.toarray(), b)
    warm = solve_cg(A, b, rtol=RTOL, atol=ATOL, maxiter=MAXITER, x0=exact)
    check(
        "CG: x0 already within the threshold gives iterations 0",
        warm.status == "converged" and warm.iterations == 0,
        f"iterations={warm.iterations}",
    )
    capped = solve_cg(A, b, rtol=RTOL, atol=ATOL, maxiter=2)
    check(
        "CG: limit counted by the callback equals maxiter",
        capped.status == "max_iter" and capped.iterations == 2,
    )


def print_sweep_time(built: BuiltSystem) -> None:
    """Measured time of one Gauss-Seidel sweep, setup excluded."""
    A, b = built.system.A, built.system.b
    upper = sparse.triu(A, 1, format="csr")
    factor = _factorize_lower(sparse.tril(A, format="csr"))
    x = np.zeros_like(b)
    repeats = 200
    started = perf_counter()
    for _ in range(repeats):
        x = factor.solve(b - upper @ x)
    sweep = (perf_counter() - started) / repeats
    print(f"  one Gauss-Seidel sweep, N={built.n}: {sweep * 1e3:.4g} ms")


def check_slow_convergence() -> None:
    """Slow monotone convergence ends max_iter, never stagnated (brief 4.3)."""
    n = 220
    A = sparse.diags_array(
        [-np.ones(n - 1), 2.0 * np.ones(n), -np.ones(n - 1)],
        offsets=[-1, 0, 1],
        format="csr",
    )
    b = np.ones(n)
    rho = np.cos(np.pi / (n + 1))
    for name in ("Jacobi", "Gauss-Seidel"):
        checked = solve_system(
            A, b, METHODS[name], rtol=RTOL, atol=ATOL, maxiter=5000
        )
        check(
            f"{name}: slow convergence ends max_iter, not stagnated",
            checked.result.status == "max_iter",
            f"status={checked.result.status}"
            f" iterations={checked.result.iterations}"
            f" rho_Jacobi={rho:.6f}",
        )


def report_smallest_mesh() -> None:
    built = build_system(MESH_STRUCTURE, MESH_TARGET_NODES)
    print(
        f"{MESH_STRUCTURE}, target_nodes={MESH_TARGET_NODES}:"
        f" N={built.n}, nnz={built.nnz}"
    )
    for name, solver in METHODS.items():
        checked = solve_system(
            built.system.A, built.system.b, solver,
            rtol=RTOL, atol=ATOL, maxiter=MAXITER,
        )
        print(
            f"  {name}: status={checked.result.status}"
            f" iterations={checked.result.iterations}"
            f" time={checked.elapsed_seconds:.4g} s"
            f" residual_passed={checked.residual_passed}"
            f" relative_residual={checked.relative_residual:.3e}"
        )
        check(
            f"{name} on the smallest mesh: converged and residual_passed",
            checked.successful,
        )
    print_sweep_time(built)


def main() -> int:
    built = build_system(MESH_STRUCTURE, SMALL_TARGET_NODES)
    print(f"Small system: N={built.n}, nnz={built.nnz}")
    A, b = built.system.A, built.system.b
    check_against_dense(A, b)
    check_update_formulas(A, b)
    check_lower_factor(A, b)
    check_cg(A, b)
    check_history_and_inputs(A, b)
    check_statuses(A, b)
    check_slow_convergence()
    report_smallest_mesh()
    if failures:
        print(f"{len(failures)} check(s) failed: {failures}")
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
