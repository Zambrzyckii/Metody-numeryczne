# Requirements: code (P2K)

> Extract of `PROJECT_BRIEF.md` v2.1. Part 1 holds the requirement slices of sections 1.2, 1.3, 1.5 and 1.8.2 that concern the code, translated to English. Part 2 is section 4 (the code plan) verbatim. The lecturer's PDFs and the starter code win on conflict (brief 0). Edit the brief first, then regenerate this file (brief 5.2).

## Part 1. Requirement slices

### 1.2 Scored goals

**Final presentation, 8 pts** (`zasady_zaliczenia_projektu_v1.pdf` p. 1, table 2, row „Końcowa", methods and results 6, introduction and collaboration with AI 2). Of the 6 pts for methods and results, 4 pts are the basic part (groups A-E), and up to 2 pts are the experimental part (`Projekt_2.pdf` p. 2, sec. 2 and p. 5, sec. 6).

| Element | Pts | Acceptance criterion | Source |
|---|---|---|---|
| Introduction and description of collaboration with AI | 2,0 | three slides on methods, work with AI, prompt, AI errors, AI review (table below). The split into five parts of 0,4 pts each is an assumption from project 1 (`Projekt_1.pdf` p. 9, table 1), because `Projekt_2.pdf` does not give it | `zasady` p. 1, table 2. `Projekt_2.pdf` p. 1-2, sec. 2 |
| A. Temperature maps | 0,5 | start map A1 and own map A2 with a **common color scale**. Description of the geometry change and the intended effect. Values of the thermal measures for both variants and the improvement achieved, for example the temperature change at a selected point. The same thermal and ambient conditions in both variants | `Projekt_2.pdf` p. 2, table 1. p. 3, „Porównanie dwóch wariantów". p. 4, sec. 5.2 |
| B. Time chart B1 | 1,0 | solution time as a function of N for LU, Jacobi and Gauss-Seidel on one chart, a separate series for each method, linear or logarithmic axis chosen for readability. Table of times and speedups. For LU separately t_setup (with factorization), t_solve and t_total,LU = t_setup + t_solve. For iterative methods the total time. Speedup s = t_total,LU / t_metody only for runs that met the required accuracy (LU too), otherwise „nie dotyczy". Time without mesh, FEM, plotting and printing, without history recording. At least four N, median of repetitions allowed | `Projekt_2.pdf` p. 2, table 1. p. 4, sec. 5.3 |
| C. Iteration chart C1 | 1,0 | number of iterations as a function of N for Jacobi and Gauss-Seidel, separate series, the values of the stopping thresholds given | `Projekt_2.pdf` p. 2, table 1. p. 4, sec. 5.4 |
| D. Residual chart D1 | 1,0 | η_j as a function of iteration number for the largest N, one chart for Jacobi and Gauss-Seidel. Linear iteration axis, logarithmic residual axis. Threshold marked and the number of iterations after which the criterion was met given. When it failed, the number of iterations performed and the status. Discussion of the differences in the course | `Projekt_2.pdf` p. 2, table 1. p. 4, sec. 5.5 |
| E. Comparative conclusions | 0,5 | which method was favorable under the studied conditions, how the results changed with N, reference to time, iterations and the final residual, limitations of the comparison. **Each conclusion supported by a specific result from the presentation** | `Projekt_2.pdf` p. 2, table 1. p. 4, sec. 5.6 |
| Experiment, track 6.1 | up to 2,0 | four requirements from table 3 at 0,5 pts each (table below) | `Projekt_2.pdf` p. 5, sec. 6 and 6.1, table 3 |

Total 2 + 4 + 2 = 8 pts. The sum of points for the experimental part does not exceed 2 (`Projekt_2.pdf` p. 5, sec. 6).

**Track 6.1, additional iterative solver CG** (`Projekt_2.pdf` p. 5, sec. 6.1, table 3). The method is `scipy.sparse.linalg.cg`, without a preconditioner (user decision, 1.7).

| Requirement from table 3 | Pts | Acceptance criterion |
|---|---|---|
| Run, describe the algorithm, present the effectiveness | 0,5 | main idea, way of determining successive approximations, requirements on the matrix (SPD), information that no preconditioner was used. Effectiveness means the number of iterations, time, the final relative residual from the original A, b and the status for each mesh. The method is to reach the required accuracy (p. 5, sec. 6, first paragraph) |
| Time chart against N for four meshes | 0,5 | B1 extended with a CG series or a separate chart with the same four meshes and LU, Jacobi, Gauss-Seidel |
| Course of the relative residual for one mesh | 0,5 | one mesh (the largest recommended), logarithmic value axis, comparison with Jacobi and Gauss-Seidel |
| Interpretation, advantages and limitations | 0,5 | conclusions from the comparisons, advantages and limitations of the method |

In the experimental part a comparison with the results of the basic part is advisable (p. 5, sec. 6, first paragraph). We compare the performance of CG with the three previously studied methods (p. 5, sec. 6.1). Performance improvement is not required for points.

**Rules for discussing results** (`zasady` p. 4, sec. 5.2). The order is the most important observation, the feature of the algorithm that explains it, and a conclusion with its scope of applicability. We explain why the result was obtained and what data the explanation rests on, and whether the conclusion concerns one case or a broader set. Tables and charts are preferred.

**Introduction and AI**, elements of 0,4 pts each (assumption from project 1), unchanged relative to the preliminary presentation.

| Element | Acceptance criterion | Source |
|---|---|---|
| Introduction, three methods | at least three slides, one per method, as in 1.8. Symbols explained, no proofs | `Projekt_2.pdf` p. 3, sec. 4. `zasady` p. 2, sec. 4, condition 7 |
| Way of working and AI setup | choice of tools, organization of work, agent roles, including code. One topic described well instead of a hundred in brief | `zasady` p. 4, sec. 5.2 |
| Chosen prompt, result, evaluation | one specific prompt with the real result and our evaluation | `zasady` p. 4, sec. 5.2 |
| AI error report | about three slides describing an example of faulty AI behavior, for example generating code that contains a bug. If there was no error, the literal declaration from `zasady` p. 4, sec. 5.3 in the masculine form | `zasady` p. 4, sec. 5.3 |
| AI review | description of the reviewer and the criteria, review prompt or excerpts, verbal and numerical grade 1-10, preferably on one slide, about four slides recommended | `zasady` p. 5, sec. 6.3 |

Additionally. The title slide contains the topic, the author and the information „Prezentacja końcowa" (assumption from project 1, upheld by user decision). The content is graded, not the quality of the delivery (`zasady` p. 2, sec. 4). The grade of the AI reviewer does not determine points (`zasady` p. 5, sec. 6.3). Slides with the mesh are optional (`Projekt_2.pdf` p. 2, sec. 3) and we omit them.

**Project, that is code** (`zasady` p. 2-3, sec. 3 and sec. 4, project conditions 1-3). The absence of any means failing the project.

- a separate ZIP with the code without the `.venv` directory, with the input data indicated by the lecturer (the starter code's EM file too, 1.5), with run instructions and with `zrodla.md` if templates or supporting materials were used. `zrodla.md` lies in the main code directory (`zasady` p. 2 and p. 3),
- code in `.py` files, no notebooks (`zasady` p. 2, sec. 3),
- correct operation of the program that generates the data shown on the slides. The lecturer usually checks this outside the class, and in case of serious deficiencies the presentation score may be zeroed (`zasady` p. 2, sec. 4, project condition 2). We have the sources ready at the class, because code analysis is occasionally required,
- we do not submit the files configuring AI tools (for example `*.md`) for grading (`zasady` p. 2, sec. 4, last sentence). The exceptions are `uruchomienie.md` and `zrodla.md`, which describe the code, and the lecturer's README files from the starter code,
- plagiarism of Python or LaTeX code zeroes the score for the project. Templates are allowed provided the sources are indicated in `zrodla.md` (`zasady` p. 3). The lecturer's starter code is such a supporting material and goes into `zrodla.md` (4.6).

`Projekt_2.pdf` has no section on archives and does not exempt from submitting the lecturer's data (searched on 2026-11-30 for the words zip, archiw, npz, zrodla, dane wej, zwalnia), so only the `zasady` apply, also for the EM file (1.5).

### 1.5 Packaging, whitelists

We pack according to whitelists, never from a directory with exclusions. Both ZIPs are built with the `zip -X` command with an explicit list of files, run in the directory from which the paths are counted.

| File | Contents |
|---|---|
| `zambrzycki_projekt2_koncowa.zip` (slides) | `slides/final/main.pdf`, `slides/final/Makefile`, all `slides/final/*.tex` including `review.tex`, `slides/common/mnstyle.sty`, the charts used on the slides from `code/out/charts/*.pdf` and `code/out/results/*.tex` (macros and table fragments). Paths preserved so that `make` works after unpacking. Of the `code/` directory only `out/` lies in this ZIP |
| `zambrzycki_projekt2_kod.zip` (code) | the contents of the `code/` directory at the root of the ZIP. `simulate.py`, `solvers/*.py` and `solvers/README.md`, `fem/*.py`, `structures/*.py` (with the own variant), `postprocessing/*.py`, `EM/*.py`, `EM/README.md`, `EM/manifest.json`, `EM/001/data4pro2.npz` (the lecturer's data, 25 573 188 B), `study/*.py`, the lecturer's `README.md`, `requirements.txt`, `uruchomienie.md`, `zrodla.md`, and `out/` with the results used on the slides. This ZIP weighs about 26 MB |

We never pack. `materials/`, `docs/`, `.claude/`, `CLAUDE.md`, `PROJECT_BRIEF.md`, `KICKOFF.md`, `plan_wystapienia.md`, LaTeX auxiliary files (`*.aux`, `*.log`, `*.nav`, `*.out`, `*.snm`, `*.toc`, `*.vrb`), `__pycache__/`, `.venv/` and the venv `pro2_env`, and the `code/results/` directory (raw runs of `simulate.py`).

**Why with the EM file.** The file `EM/001/data4pro2.npz` (25 573 188 B, SHA-256 `ada7d9b4987e218cd66afb2ef9a06f38f1e603fda4e281946b416dc9eed88467` according to `EM/manifest.json`) is the lecturer's input data. `zasady` p. 2, sec. 4, project condition 1 requires in the code ZIP „dane wejściowe wskazane przez prowadzącego" and exempts from the lecturer's shared datasets only when „instrukcja projektu zwalnia z ich przesyłania". `Projekt_2.pdf` contains no such exemption (1.3), so the rule applies directly, and the lack of input data is the lack of a mandatory condition. The starter code itself assumes this file, because `simulate.py` at line 44, with `em_data_path = None`, has a comment about the attached `EM/001/data4pro2.npz`. The file lies in the ZIP although `simulate.py` imports the `EM` module only in the `if electromagnetic_problem:` branch and with `electromagnetic_problem = 0` does not read it. The file never goes into git (0.5), and the way of copying it is described in 4.1. If eNauczanie rejects the size of the ZIP or another upload error occurs, the session reports it at the stop (6.3) and prepares a fallback variant, that is a ZIP without the file and a sentence in `uruchomienie.md` about where to get it (course 8051, module `pro2_src`). The fallback variant is approved by the user, the session does not send it itself (6.5, step 7).

The lecturer's README files (`README.md`, `solvers/README.md`, `EM/README.md`) stay unchanged. Our run description is named `uruchomienie.md` and not `readme.md`, so as not to collide with the lecturer's `README.md` on case-insensitive file systems (Windows).

The output directory outside the repo is `~/Downloads/MN-Projekt2/`. Both ZIPs and `plan_wystapienia.md` lie there (the previous file from P2W is copied to `plan_wystapienia_wstepna.md` before the new one is written, `cp -n`, without deleting).

#### 1.8.2 `scipy.sparse.linalg.cg`

The source is the SciPy 1.18.0 documentation downloaded on 2026-11-30 (`https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.linalg.cg.html`). A trial resolution of the dependencies indicated SciPy 1.18.1, so the session checks everything below on the installed version (`inspect.signature`, `help`) and logs the result. The installed version is the final source.

- The signature in the documentation is `cg(A, b, x0=None, *, rtol=1e-05, atol=0.0, maxiter=None, M=None, callback=None)`. The `tol` argument from older versions does not appear in this documentation, there is only `rtol`.
- Convergence according to the documentation, `norm(b - A @ x) <= max(rtol*norm(b), atol)`. This is the same criterion as in the course program, so we pass `rtol` and `atol` from the program to `cg` unchanged. The SciPy default values (`rtol=1e-5`, `atol=0.0`) must not be used. We pass `maxiter` explicitly, because by default it is `None`.
- It returns `(x, info)`. `info == 0` means success, `info > 0` means the tolerance was not reached and according to the documentation it is the number of iterations. `info` alone does not carry the number of iterations on success, so the number of iterations is counted by the callback (one increment of the counter per iteration).
- `callback(xk)` is called after every iteration with the current vector. The residual history requires an additional multiplication `b - A @ xk` in the callback, so we do it only with `record_history=True` (a separate run, as in the starter code).
- **Unverified, to be checked in the session on the installed version.** (a) Whether the SciPy convergence test uses the recursively updated residual and not the recomputed `b - A @ x`. An independent check is done anyway by `solve_system` from the original A, b, so the status "converged" without `residual_passed` will be detected. (b) What values of `info` occur apart from 0 and the positive ones. (c) Whether the type of `x` returned for a `float64` input is `float64` (`solve_system` requires this).

## Part 2. Code plan (brief section 4, verbatim)

### 4.1 Environment, starter code and the 25 MB file

- **Archive.** `~/enauczanie-mcp/downloads/mninf/437420/pro2_src.zip` (25.5 MB, SHA-256 `97520c6299e76551f22fa55b78cd51147e44608ecb4cdf03f2a22639988941f9` on 2026-11-30), from eNauczanie course 8051, module `pro2_src`. Unpack it into a new empty scratch directory (0.6) and work from the directory that contains `simulate.py`. The only large file is `EM/001/data4pro2.npz`, and it goes into the code ZIP (1.5).
- **Copy procedure (stage 5, step 6).** Run it after the ignore entries of 0.5 exist.
  1. `rsync -a <unpacked>/ ~/Metody-numeryczne/Projekt/Projekt2/code/`, with no exclusion. **Decision, stated once for the whole brief.** The EM data file is copied with everything else and stays on disk in `code/`, the third ignore entry of 0.5 keeps it out of git, and the code ZIP lists it explicitly (1.5). Every other section only refers to this paragraph.
  2. `git status --short` shows no `.npz` and `git ls-files code | grep -c npz` prints 0. `git check-ignore --no-index -v code/EM/001/data4pro2.npz` matches. `sha256sum code/EM/001/data4pro2.npz` equals the value in `code/EM/manifest.json`.
  3. **Baseline commit with the unmodified starter**, subject `Add Projekt 2 starter code`. Later diffs against it show exactly what we changed, and the diff is the proof for `zrodla.md`.
  4. Run `<venv>/bin/python simulate.py` from `code/` with the starter's own defaults. The expected result is exit code 2 and the message „Do uzupełnienia: Uzupełnij funkcję solve_lu ..." (starter `README.md`, first paragraph, and `simulate.py`, the `except NotImplementedError` branch). It proves that gmsh, FEM assembly and the imports work. Log N and nnz that it prints.
- **The npz is not read by our work, but it ships.** In `simulate.py` the import `from EM import load_problem` sits inside `if electromagnetic_problem:` and the package `EM` is not imported anywhere else (`postprocessing/output.py` only mentions EM in a docstring and a flag). The file is shipped because `zasady` s. 2, p. 4 requires the lecturer's input data (1.5), not because the program needs it. A `grep -rn "EM" simulate.py postprocessing` in stage 5 reconfirms the import structure, and the result is logged.
- **Python.** The starter README asks for Python 3.11 or newer, and `EM/read_EM_data.py` imports `hashlib.file_digest` (3.11). The venv uses the system Python 3.14.8. Our code stays compatible with 3.11.
- **Dependencies.** `code/requirements.txt` is the starter's own file, unchanged, with `numpy>=2.0,<3`, `scipy>=1.14,<2`, `matplotlib>=3.8,<4`, `gmsh>=4.13,<5`. We add nothing. pandas is not available and is not used.
- **Files we may change** (everything else in `code/` stays byte-identical to the baseline commit, checked with `git diff --stat <baseline> -- code` and `diff -r` against the scratch copy in stages 5, 7 and 10).

| File | Change |
|---|---|
| `solvers/lu.py`, `solvers/jacobi.py`, `solvers/gauss_seidel.py` | fill in the three functions, keep signature and docstring intent |
| `solvers/cg.py` (new), `solvers/__init__.py` | the CG solver and its export |
| `simulate.py` | the two assignments `structure_name` and `solver`, `target_nodes`, and `temperature_limits` if used. Nothing else |
| `structures/<variant>.py` (new) | copy of the chosen `*_start.py` with changed `PARAMETERS` (starter `README.md`, „Własna struktura") |
| `study/*.py` (new) | study driver, timing, charts, maps, results export, verification (4.2) |
| `uruchomienie.md`, `zrodla.md` (new) | 4.6 |

### 4.2 Layout of our new code

Modules in `study/` import each other directly and are run from `code/`.

| File | Responsibility |
|---|---|
| `study/config.py` | constants such as mesh targets, `RTOL = 1e-8`, `ATOL = 1e-12`, `MAXITER`, repeats, stagnation and divergence parameters, output paths |
| `study/system.py` | builds `LinearSystem` objects for the start and own structures at a given `target_nodes` via `structures.make_structure`, `fem.generate_mesh`, `fem.assemble` (the calls `simulate.py` makes). Records real N and nnz |
| `study/timing.py` | time measurement. For LU the split into `t_setup` and `t_solve` (4.3), for the other methods the call through `postprocessing.solution.solve_system` with `record_history=False`. Median of repeats |
| `study/run_study.py` | entry point. Runs the four meshes, all four methods, the history runs, writes results and charts |
| `study/maps.py` | A1 and A2 (3.6) and the thermal measures of both variants |
| `study/charts.py`, `study/style.py` | B1 (with the CG series), C1, D1, D1_CG and the style of 3.2 and 3.6 |
| `study/export.py` | `out/results/*.json`, `*.tex` macros, `table_b1.tex`, `table_cg.tex` (4.5) |
| `study/verify_solvers.py` | independent check on a small system (4.8). The one control script, like `verify_ema.py` in Projekt 1 |

Imports and paths. `study/` is a plain folder of scripts, not a package. Running `python study/run_study.py` puts `study/` first on `sys.path`, not the working directory, so the starter packages `solvers`, `fem`, `structures` and `postprocessing` would not import. Therefore every entry script (`run_study.py`, `verify_solvers.py`) starts by prepending the code root, `Path(__file__).resolve().parent.parent`, to `sys.path`, and `study/config.py` defines `CODE_ROOT` from the same expression. Every path, `out/` included, resolves against `CODE_ROOT` and never against the working directory, so the commands work from any directory and from the unpacked ZIP. Modules of `study/` import each other by plain module name.

Entry points.

| Command (from `code/`) | Produces |
|---|---|
| `python study/run_study.py` | the whole study, all charts and results into `out/` |
| `python study/run_study.py --quick --out DIR` | the smallest mesh only, one repeat, history run, charts of the quick data, into `DIR`. Never touches the committed `out/` |
| `python study/verify_solvers.py` | the check of 4.8 |
| `python simulate.py` | one run of the starter program with our variant and LU, like the lecturer would |

### 4.3 What the solvers do

**Common.** Signature as in the starter stubs (`A`, `b`, keyword-only `rtol`, `atol`, `maxiter`, `x0`, `record_history`), result `SolverResult(x, status, iterations, history)` from `solvers/common.py`. `x` has the dtype of `b` (checked by `solve_system`). Inputs are never modified. The initial guess is the zero vector when `x0 is None`, as the starter passes. The threshold is `max(atol, rtol * ||b||_2)`, the same value `solve_system` computes. The five statuses are `converged`, `max_iter`, `stagnated`, `diverged`, `breakdown` (`solvers/common.py`). `Projekt_2.pdf` s. 4, p. 5.1 names four outcomes (accuracy reached, limit exhausted, stagnation, divergence). `breakdown` is the starter's fifth status for numerical failure such as a zero diagonal, and slides state it only if it occurs.

**LU.** `scipy.sparse.linalg.splu` on a CSC copy of A, then `lu.solve(b)`. Status `converged` when the factorization succeeds, `breakdown` when it raises. Library defaults (ordering) are kept and the session states which backend and ordering the installed documentation names (`help(splu)`), because the slides cite the library (`Projekt_2.pdf` s. 4, p. 5.1). A conversion to CSC that the call needs is part of `t_setup`, and the format of `system.A` after `assemble` is checked and logged.

**The split LU timing.** The starter times the whole solver call, which gives `t_total,LU` only. `Projekt_2.pdf` s. 4, p. 5.3 needs `t_setup`, `t_solve` and their sum, and the cost of a single solve must include a fresh factorization. `study/timing.py` therefore measures, per repeat, `t_setup` (CSC conversion if needed and `splu`) and `t_solve` (`lu.solve(b)`) separately with `time.perf_counter`, and `t_total,LU = t_setup + t_solve` (the median of each over the repeats, and the median of the sums is also stored, with the difference logged). Each repeat factorizes again. This script bypasses `solve_system`, so it **recomputes the final relative residual itself** from the original float64 A, b and x with the same criterion, and it cross-checks its `t_total,LU` against the `solve_system` LU time of the same mesh (the two must agree within 25 percent, otherwise the session investigates and logs).

**Jacobi, vectorised.** Per iteration `r = b - A @ x`, stop test on `||r||_2`, then `x = x + dinv * r` with `dinv = 1 / diag(A)`. This equals the component formula of 1.8 (`x_i + (b_i - sum_l a_il x_l) / a_ii`) and costs one sparse product per iteration, and the residual of the test is a by-product. The docstring states the equivalence. A zero on the diagonal gives `breakdown`. No Python loop over N in the iteration.

**Gauss-Seidel, sparse triangular solve.** With `A = D - E - F`, one forward sweep is `(D - E) x_new = F x + b`, that is `x_new = L \ (b - U @ x)` with `L = tril(A)` (including the diagonal) and `U = triu(A, 1)`. The expected approach is `scipy.sparse.linalg.spsolve_triangular` on a CSR `L`, with `L` and `U` built once as setup. **The coder measures the cost of one sweep on the smallest mesh before anything else** and reports it, because the speed of `spsolve_triangular` in the installed SciPy is not known to this brief, and a per-row Python loop would make 50 000 sweeps on N = 4000 impractical. If a sweep is too slow, the coder proposes the alternative with a measured cost (for example a one-time `splu` of `L` with natural ordering, used as a triangular solver) and the orchestrator decides and logs. The residual test uses `b - A @ x` after each sweep. If the coder uses an incremental residual instead, the code reviewer checks it against an explicit residual at the end and the history uses the explicit one. A sweep that runs forward in the natural node order is the method of 1.8.

**Stopping, statuses, limit.**

- `converged` when `||b - A x||_2 <= max(atol, rtol ||b||_2)`. If x0 already satisfies it, `iterations = 0`.
- `max_iter` when the iteration limit is reached first. The limit is a setting in `study/config.py`, equal to the starter's `iteration_limit = 50000` unless the smallest-mesh timings show that 50 000 sweeps cannot fit the time budget (0.3), and it is stated on slides 9 and 10. The starter's solver stubs have a default of 20 000, which the session logs as a discrepancy and does not rely on.
- `diverged` when `||r||_2` exceeds a documented multiple of `max(||b||_2, 1)` (the coder proposes the multiple, for example 1e8, and the orchestrator logs it), or when x or r stop being finite. The solver returns **before** a value overflows, because `postprocessing/solution.py` rejects a history with non-finite entries and raises `ValueError`.
- `stagnated` when the best residual norm of the last `W` iterations (a documented window, for example 1000 or more) did not improve on the best norm before the window by a documented relative margin, chosen so that it **cannot fire on slow monotone convergence** (the spectral radius of Jacobi can be close to 1 on this problem) and it does fire on a round-off plateau. The code reviewer checks the argument.
- `history` is filled only when `record_history=True`, with `(j, ||b - A x^(j)||_2)` for `j = 0, 1, ..., iterations` (`solvers/README.md` allows entry 0). Strictly increasing integers, finite non-negative norms, nothing beyond the executed iterations. Otherwise the list is empty.
- One iteration is one full update of all N unknowns (`solvers/README.md`, „Iteracje i historia").

**CG** (`solvers/cg.py`, `solve_cg`). A thin wrapper over `scipy.sparse.linalg.cg` (1.8.2). It passes `rtol`, `atol`, `maxiter` and `x0` from the call, never the SciPy defaults. A callback increments an iteration counter (the cost of one integer increment per iteration is part of the measured time, and the slide conditions say so), and with `record_history=True` the callback also appends `(j, ||b - A xk||_2)`. Status. `info == 0` gives `converged`, `info > 0` gives `max_iter`, a non-finite x gives `breakdown`, any other `info` is mapped as the installed documentation says and logged. Stagnation and divergence of CG are not detected separately unless they occur (the coder reports the observed behaviour). The independent residual check of `solve_system` decides whether `converged` counts as `successful`. If SciPy reports success while the true residual fails the threshold, the session investigates and logs it, and it never relaxes ε for CG alone (6.2, stage 7).

### 4.4 The study

- **Own variant and four meshes.** The four-mesh series (N about 500, 1000, 2000, 4000, ratio about 1:2:4:8, `Projekt_2.pdf` s. 3, p. 5.1) runs on the **own variant** of the structure (the instruction says „Dla własnej geometrii przygotuj cztery gęstości siatki", and „Dla wariantu startowego nie trzeba powtarzać całej serii"). `target_nodes` is an orientation (starter `README.md`). The session finds the four values of `target_nodes` that give real N close to the ratio and reports the **real** `N = len(system.b)` and `nnz` of each (stage 6). The start variant is solved once, on one mesh, for A1 and its measures.
- **Methods.** LU, Jacobi, Gauss-Seidel and CG on each of the four meshes, all on the same A, b.
- **Timing.** `time.perf_counter` around the solver call, history off. One discarded warm-up call, then `R` repeats and the **median** (`R = 5`, and `R = 3` for the largest mesh and `R = 1` for failed runs, which can take long, all stated on slide 9). Mesh generation, FEM assembly, format conversion done before the call, plotting and printing are outside the timer (`Projekt_2.pdf` s. 4, p. 5.3, and starter `README.md`, „Wynik i jego kontrola"). Runs are sequential on an otherwise idle machine, and the machine, Python, numpy, scipy, matplotlib and gmsh versions are written to the results.
- **History runs.** Separate calls with `record_history=True` for Jacobi and Gauss-Seidel on the **largest** mesh (D1) and for CG on the same mesh (D1_CG). The iteration counts of the history run and the timing run must be equal, and the check is logged.
- **Final residual.** For every run the relative residual from the original A, b (`CheckedSolution.relative_residual`, `residual_passed`, `successful`). `s` is computed only for runs with `successful` true (LU included), otherwise the table shows „nie dotyczy".
- **Speed-up.** `s_method = t_total,LU / t_method`, `s_LU = 1` (`Projekt_2.pdf` s. 4, p. 5.3).
- **Expected behaviour is not a result.** Jacobi may be slow or fail, and Gauss-Seidel will need many iterations on a fine mesh. The session documents what happens and does not fake anything. The structure choice of stage 6 is gated on both iterative methods reaching ε = 10⁻⁸ within the limit, so failed runs should be rare. Rules for a method that still does not reach it are the routes (a) to (d) in stage 7, step 4 (6.2). `Projekt_2.pdf` s. 3-4, p. 5.1 allows relaxing ε only when limited precision prevents the required accuracy, and gives full points for a documented divergence with the implementation error excluded. An exhausted iteration limit is neither of these. It is never presented as convergence and never a reason to relax ε.

### 4.5 Results export (as in Projekt 1, ADR-4)

The program writes, the slides read with `\input`.

- **Files in `code/out/` (committed).** `out/charts/*.pdf` and `out/results/basic.json`, `basic.tex`, `cg.json`, `cg.tex`, `table_b1.tex`, `table_cg.tex`. `*.json` holds every number unrounded, `*.tex` holds the macros and the table fragments for the slides. The folder `code/results/` is a different thing, the raw timestamped runs of `simulate.py` (ignored, 0.5).
- **Macro names** contain letters only (LaTeX does not allow digits in macro names), are prefixed `\res` and follow `\res<Quantity><Method><Mesh>` with Method in `Lu`, `Jac`, `Gs`, `Cg` and Mesh in `A`, `B`, `C`, `D` (A is the smallest mesh). Examples, `\resNMeshA`, `\resNnzMeshD`, `\resTimeTotalLuA`, `\resSetupLuA`, `\resItersJacD`, `\resStatusGsD`, `\resSpeedupGsB`, `\resFinalEtaCgD`, `\resAGain`, `\resDIterGsD`. Statuses are written as text macros.
- **Formatting.** Macros hold formatted numbers without units, with a Polish decimal comma. The slide adds the unit. Times in seconds to three significant digits, residuals in scientific notation (`$1{,}2\cdot10^{-9}$` style), no rounding during computation.
- **Outputs are generated artifacts and are committed with the code that produced them**, so the slides compile from the repo without running Python. The quick mode writes elsewhere (4.2), so reruns never overwrite them.
- The macro file `basic.tex` also carries the run context for slide 9 (versions, repeats, limit, the effective thresholds).

### 4.6 The code ZIP

- **Contents.** Section 1.5. The ZIP root is the content of `code/`.
- **`uruchomienie.md`** (Polish, the description of how to run). It states the requirements (Python 3.11 or newer, packages from `requirements.txt` in a venv outside the code directory, the starter's note about `libglu1-mesa`), the commands in 4.2 and which file each chart ID comes from (A1 and A2 in `out/charts/A1_A2.pdf`, B1, C1, D1, D1_CG), how long the full run took on the author's machine, a table of which files are the lecturer's unchanged, which are the lecturer's and filled in by us, and which are ours (from the baseline diff), what `--quick` checks, and the **EM note**. The EM note says that the folder `EM/` is the lecturer's code, that its data file `EM/001/data4pro2.npz` is the lecturer's input data and is included unchanged (its SHA-256 equals `EM/manifest.json`), that the electromagnetic problem is not part of this work, that `simulate.py` with `electromagnetic_problem = 0` never reads the file, and how to point to another data file (`em_data_path` in `simulate.py`, as `zasady` s. 2, p. 4 asks the description to explain). It never names a path from the author's machine (the starter's relative `../pro2_env` is fine).
- **`zrodla.md`** (Polish). The starter code of the lecturer (archive `pro2_src.zip` from course „Metody Numeryczne Informatyka" on eNauczanie, module `pro2_src`, the list of unchanged and changed files), the algorithm CG after Saad (Algorithm 6.18) used through SciPy, the packages (`numpy`, `scipy`, `matplotlib`, `gmsh`) installed by `pip`, the font TeX Gyre Heros if used, and „Nie wykorzystano zewnętrznych szablonów LaTeX" for the slides. The deck uses only the project's own `mnstyle.sty`.
- **No `.venv`, no `__pycache__`, no `results/`, no `.md` AI configuration files.** The zip list is explicit (1.5).

### 4.7 Build conventions

- **Slides `Makefile`.** Plain `pdflatex` twice, no `latexmk` (ADR-8). Targets `all` and `clean`. The `Makefile` does not run Python. It reads charts and macros from `../../code/out/` by relative paths, and its dependency line lists `../../code/out/charts/*.pdf` and `../../code/out/results/*.tex`.
- **Slides ZIP structure.** `slides/final/`, `slides/common/` and `code/out/` with the used files only, as in 1.5.
- **Style.** PEP 8, English identifiers. Symbols map to the instruction as follows. `A`, `b`, `x` stay `A`, `b`, `x`, `eta_j` is `relative_residual`, `epsilon` is `rtol`.

### 4.8 Verification for each code task

| Check | Pass criterion |
|---|---|
| `python study/verify_solvers.py`, also started from another working directory | on a small system built from the same FEM code (target about 150 unknowns), Jacobi, Gauss-Seidel and CG each end `converged` with `residual_passed`, and their `x` differ from a dense reference solution (`numpy.linalg.solve` on `A.toarray()`, allowed **only in this script**) by at most `1e-6` relative, and the vectorised Jacobi update equals the componentwise formula on that system within `1e-12`. Gauss-Seidel equals a reference loop sweep on a tiny system |
| `solve_system` per method on the smallest mesh | status as expected and `residual_passed` true, or a documented non-success |
| History run against timing run | the same iteration count, history strictly increasing, the last entry equal to the checked residual norm within `1e-12` relative |
| Starter files | `diff -r` against the baseline commit shows changes only in the files of 4.1 |
| `code-reviewer` | verdict APPROVE against `docs/requirements-code.md` |
| Quick command | `python study/run_study.py --quick --out <tmp>` ends with exit code 0 and writes every expected file |
