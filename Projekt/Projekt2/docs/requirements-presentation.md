# Requirements: final presentation (P2K)

> Extract of `PROJECT_BRIEF.md` v2.4, sections 1.2 to 1.5, 1.8 and 1.8.1, translated to English. Sources are `materials/Projekt_2.pdf` (`Projekt_2`), `materials/zasady_zaliczenia_projektu_v1.pdf` (`zasady`) and `materials/harmonogram_2026_v3.pdf` (`harmonogram`). In references, "p. N" is the PDF page and "sec." is the section number. Quotations from the lecturer's PDFs stay in Polish. The PDFs win on conflict. Edit the brief first, then regenerate this file (brief 5.2). Every page reference was re-checked against the PDFs on 2026-11-30.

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

### 1.3 Failing gates

The absence of any of the following elements means failing until corrected (`zasady` p. 2, sec. 4).

**Every presentation** (`zasady` p. 2, sec. 4, conditions 1-8)

- attendance at the class, also when the user is not drawn to present (condition 1, who presents is described in `zasady` p. 4, sec. 5.1),
- at least 50% of the points,
- PDF built by compiling LaTeX, the compilation defined in `Makefile`,
- numbering „n/N" on every slide,
- three groups of slides (introduction on the algorithm, AI errors or declaration, AI review),
- ZIP with the PDF, `Makefile` and the files needed for compilation, submitted to eNauczanie.

**Format** (`zasady` p. 4-5, sec. 6.1)

- 16:9 (`aspectratio=169`), preparation for full-screen 4K UHD,
- about 8 minutes of presentation, the full PDF documents all required elements, slides with details are discussed briefly,
- legibility from the audience's place, data series distinguished also by line style or symbol shape,
- charts in vector format, no screenshots of charts,
- fonts embedded,
- PDF checked in full-screen mode for legibility, cropping, overlapping of content and symbols.

**Project, that is code** (`zasady` p. 2-3, sec. 3 and sec. 4, project conditions 1-3). The absence of any means failing the project.

- a separate ZIP with the code without the `.venv` directory, with the input data indicated by the lecturer (the starter code's EM file too, 1.5), with run instructions and with `zrodla.md` if templates or supporting materials were used. `zrodla.md` lies in the main code directory (`zasady` p. 2 and p. 3),
- code in `.py` files, no notebooks (`zasady` p. 2, sec. 3),
- correct operation of the program that generates the data shown on the slides. The lecturer usually checks this outside the class, and in case of serious deficiencies the presentation score may be zeroed (`zasady` p. 2, sec. 4, project condition 2). We have the sources ready at the class, because code analysis is occasionally required,
- we do not submit the files configuring AI tools (for example `*.md`) for grading (`zasady` p. 2, sec. 4, last sentence). The exceptions are `uruchomienie.md` and `zrodla.md`, which describe the code, and the lecturer's README files from the starter code,
- plagiarism of Python or LaTeX code zeroes the score for the project. Templates are allowed provided the sources are indicated in `zrodla.md` (`zasady` p. 3). The lecturer's starter code is such a supporting material and goes into `zrodla.md` (4.6).

`Projekt_2.pdf` has no section on archives and does not exempt from submitting the lecturer's data (searched on 2026-11-30 for the words zip, archiw, npz, zrodla, dane wej, zwalnia), so only the `zasady` apply, also for the EM file (1.5).

### 1.4 Deadlines

| Deadline | What | When |
|---|---|---|
| P5 | Final presentation of project 2 | Wednesday **2026-12-02, 11:15-13:00**, group `pro_gr3a` (`harmonogram_2026_v3.pdf` p. 3, table 2 and the list of groups) |
| P2K ZIP deadline | two ZIPs, both in one submission | at the latest one hour before the class, that is **2026-12-02, 10:15** (`zasady` p. 3, sec. 4.1, „jeden dla prezentacji wstępnej i dwa dla końcowej"). **Internal target 10:00** |
| P2W | preliminary presentation | talk 2026-11-18, ZIP sent 2026-11-16 21:33, state "submitted", not yet graded (`get_assignment_status(27573)`, 2026-11-30) |

A delay costs 0,2 pts for each started 24 h of ZIP delay and 0,2 pts for each day of delay of the talk, and the larger of these values counts (`zasady` p. 3, sec. 4.1). The schedule reserves that the dates may change and that a change will be announced on eNauczanie (`harmonogram_2026_v3.pdf` p. 3). At the start of stage 10 the orchestrator calls `get_recent_changes` (the tool has no course filter), selects the entries of course 8051 and records the result in the log.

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

### 1.8 Introduction content (verified theory)

This section is the source of the content of slides 2-5 and 13. The orchestrator verified the sources before writing the brief. The session re-verifies only the lecturer's PDFs, not the literature. If during the work any claim from this section turns out to be wrong, the session removes it from the slide and logs it.


**Literature.** Y. Saad, *Iterative Methods for Sparse Linear Systems*, 2nd ed., SIAM 2003, full text at `https://www-users.cse.umn.edu/~saad/IterMethBook_2ndEd.pdf` (the PDF page number is the book page number plus 20). Indicated by the lecturer (`Projekt_2.pdf` p. 3, sec. 4, ch. 4 discusses Jacobi, Gauss-Seidel and convergence). The second source for Gauss-Seidel in the SPD case is the lecture notes *Numerical Analysis, Part II*, Cambridge, Fawzi 2021, Cor. 4.13. For LU the sources are the UCLA EE133A notes (Vandenberghe, lecture 7, `lineqs.pdf`) and a standard textbook fact (e.g. the entry "LU decomposition").

**Note on notation** (decision of the brief's author, because the lecturer's PDF wins over Saad).

- We write matrices in bold capital letters, vectors in bold lowercase letters, scalars in plain type (`Projekt_2.pdf` p. 1, footnote 1). In LaTeX `\mathbf`.
- From Saad we take the decomposition A = D − E − F, the iteration matrices G_JA and G_GS and the names of the methods.
- We write the components as the lecturer does, that is x_i, b_i, a_ij (`Projekt_2.pdf` p. 8, A.2), and not ξ_i, β_i as in Saad.
- The iteration index is **j**, as in the lecturer's formula (2) (`Projekt_2.pdf` p. 3). Saad writes k. Slide 2 gives this mapping in one line (k in Saad is j for us).
- One index across the whole deck.

**Slide 2, context** (equations (1), (2), legend for four lines)

- Ax = b, A ∈ R^{N×N}, x, b ∈ R^N, with A (sparse) and b known and x sought (`Projekt_2.pdf` p. 1, equation (1)). N is the number of unknowns, not the number of triangles (p. 3, sec. 5.1).
- For the heat conduction model A is sparse, symmetric, positive definite (SPD) after eliminating the prescribed temperatures, under the assumptions of appendix A (p. 3, sec. 5.1, p. 8, A.2). SPD does not automatically apply to the electromagnetic problem (p. 3). The slide does not discuss that problem.
- Residual r^(j) = b − A x^(j), relative norm η_j = ‖r^(j)‖₂ / ‖b‖₂, condition η_j ≤ ε, ε = 10⁻⁸ (recommended value) (`Projekt_2.pdf` p. 3, equation (2)).
- Constants from the instruction (ε = 10⁻⁸, numbering of equations) are definitions, not results (2.3).
- Saad uses ‖r_k‖/‖r_0‖ (Example 6.1, p. 167), which is the same only for x_0 = 0. The slides use the course definition.

**Slide 3, LU**

- A = LU, L lower triangular with ones on the diagonal, U upper triangular. We solve the system Ax = b in two steps. Ly = b by forward substitution, then Ux = y by backward substitution.
- With pivoting (of rows) the decomposition PA = LU exists for every nonsingular matrix. For a nonsingular matrix without pivoting it exists if and only if all leading principal minors are nonzero (textbook fact). For a singular matrix this condition is not necessary (counterexample from the AI reviewer, iteration 1, `docs/ai-log.md`).
- For a dense matrix the factorization costs about (2/3) N³ operations, and each solution of the two triangular systems costs O(N²). One factorization thus serves many right-hand sides (Vandenberghe, lecture 7).
- For a sparse matrix elimination creates nonzero elements in places of zeros (fill-in), and permuting rows and columns reduces it (Saad, sec. 3.6, p. 96, Example 3.3, p. 82-83).
- **Do not put** on the slides unverified orders of fill-in or operation counts for the 2D FEM matrix.

**Slide 4, Jacobi**

- Decomposition A = D − E − F. D is the diagonal of A, −E its strictly lower part, −F its strictly upper part (Saad, equation (4.2), p. 105). We assume a_ii ≠ 0 (p. 106).
- Component formula (Saad, equation (4.4), p. 106) in our notation x_i^(j+1) = (b_i − Σ_{l≠i} a_il x_l^(j)) / a_ii. It uses only the values from the previous iteration (p. 112). The summation index is different from i, e.g. l.
- Vector form x^(j+1) = D⁻¹(E + F) x^(j) + D⁻¹ b (equation (4.5)). Iteration matrix G_JA = I − D⁻¹A (equation (4.19), p. 112).
- Convergence conditions. The iteration x^(j+1) = G x^(j) + f converges for every x^(0) and f if and only if the spectral radius ρ(G) < 1 (Saad, Thm 4.1, p. 115). A sufficient condition is strict or irreducible diagonal dominance of A, written row-wise |a_ii| > Σ_{l≠i} |a_il| (Saad, Thm 4.9, p. 121, where Saad's definition 4.5 is written column-wise).
- **SPD does not guarantee the convergence of Jacobi** (`Projekt_2.pdf` p. 5, sec. 6.1). A sufficient condition for SPD is that 2D − A is also SPD (Fawzi, Cor. 4.13(2)). The textbook theorem number for this condition is **unverified**, so the slide cites Fawzi's notes or gives no number.

**Slide 5, Gauss-Seidel**

- Forward version (Saad, equation (4.7), p. 107). For the components with index l < i new values are used, for l > i old ones. A new component is used immediately after it is computed (p. 106-107). In our notation x_i^(j+1) = (b_i − Σ_{l<i} a_il x_l^(j+1) − Σ_{l>i} a_il x_l^(j)) / a_ii.
- Matrix form (D − E) x^(j+1) = F x^(j) + b (equation (4.8)). Iteration matrix G_GS = I − (D − E)⁻¹ A (equation (4.20)).
- It overwrites the components in place, so it needs less memory, and it usually converges faster than Jacobi (Saad, p. 112).
- Convergence conditions. The same ρ(G) < 1 (Thm 4.1) and diagonal dominance (Thm 4.9, p. 121) as for Jacobi. For SPD Gauss-Seidel converges, because it is the SOR method with ω = 1, and SOR converges for 0 < ω < 2 for a symmetric positive definite A (Saad, Thm 4.10, p. 122). Fawzi states this directly, Cor. 4.13(1). `Projekt_2.pdf` p. 5, sec. 6.1 phrases it with the reservation „w arytmetyce dokładnej" and the slide keeps this reservation.


**Supplement to slide 2 for the final presentation.** The course program assesses accuracy with the criterion `‖b − Ax‖₂ ≤ max(atol, rtol·‖b‖₂)`, and for b = 0 with the absolute condition `‖b − Ax‖₂ ≤ atol` (starter code, `README.md`, section „Ustawienia w simulate.py", and `postprocessing/solution.py`, variable `threshold`). With `rtol = ε = 10⁻⁸` and nonzero b this is the condition η_j ≤ ε from equation (2), as long as `rtol·‖b‖₂ ≥ atol`. The starting values in `simulate.py` are `relative_tolerance = 1e-8` and `absolute_tolerance = 1e-12`. The slide gives both numbers and says that the larger of the two applies.

**Supplement to the conclusions for the final presentation (v2.3).** For the iteration x^(j+1) = G x^(j) + f the error d_j = x^(j) − x_* satisfies d_j = G^j d_0. The convergence factor ρ = lim_{j→∞} (‖d_j‖ / ‖d_0‖)^{1/j} equals ρ(G), and the convergence rate is τ = −ln ρ (Saad, sec. 4.2.1, p. 116, page checked in the P2K session with `pdftotext -layout -f 136 -l 136`). Asymptotically the error therefore shrinks by the factor ρ(G) per iteration, and the number of iterations needed to reduce the error by a given factor grows like 1/τ. The conclusions slide may derive from this that the growth of the Jacobi and Gauss-Seidel iteration counts with N means ρ(G) closer to 1 on the finer mesh. This is an inference from the measurement, not a measured value, so the slide prints no number for ρ(G). For CG the bound (6.128) depends on √κ, not on κ (p. 215, „the condition number of A is now replaced by its square root”). From 2q^m ≤ δ and ln(1/q) ≥ 2/√κ it follows that at most about (√κ/2)·ln(2/δ) iterations guarantee a reduction of the A-norm error by the factor δ. The slide may say that the slower growth of the CG iteration count is consistent with this bound. The slides do not claim how κ or ρ(G) depend on N for the FEM matrix, because no source for that was verified.

**What the slides do not do.** They do not prove theorems (`Projekt_2.pdf` p. 3, sec. 4). They do not give numbers that do not come from the macros in `code/out/results/` or from definitions in the instruction. They do not claim in advance that one method will win on FEM matrices. That is a measurement result, which the slides give with a number. They do not mention structures other than the chosen one.

#### 1.8.1 Conjugate gradient method (CG)

The source is Saad (the same book), the page numbers are the numbers from the headers of the book's pages, checked with the command `pdftotext -layout -f N -l N` on the file `IterMethBook_2ndEd.pdf` (the PDF page number is the book page number plus 20). The table of contents of the book gives page 195 for sec. 6.7 and page 213 for sec. 6.11.3, while the page headers and the content indicate pages 196 and 214. In case of a discrepancy we trust the page headers. Saad uses the iteration index j in CG too, so the notation agrees with the instruction.

**Algorithm** (Saad, Algorithm 6.18, title at the bottom of p. 199, steps on p. 200). In our notation.

```text
r(0) = b - A x(0),  p(0) = r(0)
dla j = 0, 1, ... aż do zbieżności
    alpha_j = (r(j), r(j)) / (A p(j), p(j))
    x(j+1) = x(j) + alpha_j p(j)
    r(j+1) = r(j) - alpha_j A p(j)
    beta_j = (r(j+1), r(j+1)) / (r(j), r(j))
    p(j+1) = r(j+1) + beta_j p(j)
```

- Besides the matrix A four vectors must be stored (x, p, Ap, r), which Saad states directly (p. 200). One multiplication A p(j) per iteration follows from the form of the algorithm, not from a sentence of Saad, so on the slide it appears as a description of the steps.
- **CG requires a symmetric positive definite A.** Saad describes CG as a technique for sparse SPD systems (p. 196, beginning of sec. 6.7). The SciPy documentation says "A must represent a hermitian, positive definite matrix" (1.8.2). A from the heat model is SPD under the assumptions of appendix A (`Projekt_2.pdf` p. 8, A.2), and `Projekt_2.pdf` p. 5, sec. 6.1 lists CG as a method for such matrices.
- **Minimization property.** For SPD the approximation x(j) minimizes the A-norm of the error on the affine space x(0) + K_j (Saad, Prop. 5.2, p. 137, Lemma 6.28, p. 214). The Krylov space K_j is span{r(0), A r(0), ..., A^(j−1) r(0)}.
- **Rate estimate.** Saad, Theorem 6.29 on p. 214 and equation (6.128) on p. 215 give the inequality ‖x* − x_m‖_A ≤ 2 ((√κ − 1)/(√κ + 1))^m ‖x* − x_0‖_A, where κ = λ_max / λ_min is the spectral condition number. This is an estimate of the A-norm of the **error**. It is not an estimate of η_j and the slide must not present it as one. Saad notes that the estimate is similar to the one for the steepest descent method, but κ is replaced by √κ (p. 215).
- **Finiteness in exact arithmetic.** Saad has no numbered theorem saying that CG terminates after at most N steps. The bibliographic notes (p. 226-227) say that in inexact arithmetic the method "does not terminate in n steps as is predicted by the theory". The slide may say exactly that much, that is, that the theory predicts termination after at most N steps, and in floating-point arithmetic this is not so. The conclusion is a composite of verified facts (Prop. 5.2, p. 137, Prop. 6.1 and 6.2, p. 158, where the degree of the minimal polynomial of a vector does not exceed n), and the sentence itself is not a numbered theorem of Saad.
- **Preconditioner.** We do not use one (user decision, 1.7). The slide says this in one sentence. Preconditioning is an option of track 6.1, not an additional requirement (`Projekt_2.pdf` p. 5, sec. 6.1).
- **Prohibition.** The slide does not claim in advance that CG is faster than Jacobi and Gauss-Seidel or than LU. That is a measurement result.

