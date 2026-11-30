# Requirements: charts, maps and tables (P2K)

> Part 1 is section 3.6 of `PROJECT_BRIEF.md` v2.7 verbatim. Part 2 lists the chart, map and table requirements of `Projekt_2.pdf` pp. 2-5 and `zasady` p. 5, translated to English. The method colours, line styles and markers are in section 3.2 of `docs/presentation-style.md`. The PDFs win on conflict. Edit the brief first, then regenerate this file (brief 5.2).

## Part 1. Chart style (brief 3.6, verbatim)

### 3.6 Chart style (matplotlib)

Charts are written by `code/study/charts.py` using `code/study/style.py`. They are vector PDFs. The same file feeds the slide and the lecturer's run of the code.

- **Format.** Vector PDF only, no rasterized artists. Generated at the **exact final size** it will occupy on the slide and included without scaling (`\includegraphics{...}`, no `width=`), so chart font sizes equal the sizes in the code.
  - Full width, 144 × 58 mm. Stacked pair, one figure of 144 × 64 mm with two panels. Table slides and equation slides take no chart.
  - `A1_A2.pdf`, two maps in one figure with one shared colour bar, at most 144 × 64 mm. Side by side or stacked, chosen by the aspect ratio of the structure.
  - The sizes leave room for a frame title and two lines of text above the footline on a 16:9 slide. The session measures them on the built deck and may change the heights in `style.py`, logging it.
- **Font.** TeX Gyre Heros, loaded with `matplotlib.font_manager.fontManager.addfont` from the TeX Live path if the file exists, otherwise a silent fallback to the matplotlib default. A missing font file must never crash generation (the lecturer may run the code on Windows).
- **Sizes.** Tick labels 8 pt, axis labels 9 pt, chart title 9 pt bold, line width 1.2-1.6 pt (the dotted CG line 1.8 pt), markers 5-6 pt. Fonts embedded in the PDF (`pdffonts`).
- **Required elements** (`Projekt_2.pdf` s. 4, p. 5.1, „Oznacz osie, jednostki, metody i warianty oraz stosuj spójne legendy. Wskazane jest podanie nazw bibliotek"). In-figure title with the chart ID and the quantity, for example `B1 · czas rozwiązania w funkcji N`. Both axes labelled with units. A legend covering every series and marker. The same method has the same style on every chart (3.2). **v2.6 (user decision of 2026-11-30).** The in-figure title is the chart ID alone (`B1`, `C1`, `D1`), the A1 and A2 panel titles keep the ID and the variant name, and `D1_CG.pdf` has no title. The IDs stay because `Projekt_2.pdf` s. 2 assigns them to the charts.
- **Axes.** Top and right spines removed, horizontal grid in `mnGrid`, legend without a frame.
- **A1 and A2.** One shared colour scale from `temperature_limits=(T_min, T_max)`, where the limits are the minimum and maximum of the restored temperature fields of **both** solutions (`Projekt_2.pdf` s. 4, p. 5.2, and the `temperature_limits` setting of `simulate.py`). One colour bar labelled „Temperatura [°C]". The figure is drawn by `study/maps.py` from `system.restore(x)` and the mesh (`fem/` stays untouched), because the starter's own `temperature.pdf` is an 8 × 5 inch figure with 10 pt text, which becomes unreadable when scaled to half a slide. The starter's `temperature.pdf`, produced by `simulate.py` with the same limits, is the cross-check of the maps. Axes in millimetres as the starter has them. The selected measure point, if one is used, is marked on both maps.
- **B1.** Total solution time in seconds against the real N, one series per method, **log-log axes**. Reason. N spans a factor of 8 and the times of LU against the iterative methods may span orders of magnitude, so log-log keeps all series readable (`Projekt_2.pdf` s. 4, p. 5.3, „Skalę osi wybierz tak, aby porównanie było czytelne"). A different scale is allowed if the session logs why. Markers at the real N of each mesh. Failed runs get the cross marker with the status written next to it, and their time is labelled as time to abort (`Projekt_2.pdf` s. 4, p. 5.1). B1 carries a fourth series for CG, labelled „CG (eksperyment)" in the legend (Table 3 row 2 allows extending B1). If that makes B1 unreadable, the session may split it into B1 and `B1_CG.pdf` (1.7, slide limit) and logs why.
- **C1.** Iterations against the real N, one series for Jacobi and one for Gauss-Seidel. The legend or a text box states the stopping thresholds (`rtol`, `atol`, so the effective threshold) and the iteration limit, and a horizontal dotted line marks the limit. Failed runs with the cross marker and the status. Log-log axes when the series span more than a decade, otherwise linear. **v2.6.** The text box is replaced by the legend title „kryterium η_j ≤ 10⁻⁸”, with the value taken from `rtol`. It is used only when rtol·‖b‖₂ ≥ atol on every mesh, which the program checks before drawing, otherwise the chart keeps the full threshold text. The dotted limit line keeps its label.
- **D1.** η_j against the iteration number for the largest N, one chart with Jacobi and Gauss-Seidel. **Linear iteration axis and logarithmic residual axis** (`Projekt_2.pdf` s. 2, tab. 1). A horizontal dotted line at ε with its value in the legend, and a marker with the label „j = ..." where each curve first meets the threshold. A method that did not reach it ends in a cross with the number of executed iterations and the status. When the iteration counts of the two methods differ by more than a factor of ten, the figure is a stacked pair, the top panel with the full range and the bottom panel (same data) zoomed to the shorter run. The axis stays linear in both. `D1_CG.pdf` is a second figure with CG, Jacobi and Gauss-Seidel on the largest mesh, the log residual axis required by Table 3 row 3. Its iteration axis may be logarithmic when CG needs orders of magnitude fewer iterations, because only D1 itself is bound to the linear axis. **v2.6.** `D1_CG.pdf` has no title, so its tick labels alone show the axis type.
- **Failed runs everywhere.** One shared marker and label convention, defined once in `style.py`.
- **Shared x-range.** Stacked pairs use `sharex` with an identical x range.

**Table layout (B1 table and CG table).** `booktabs`, `\footnotesize`, written by the program as `\input` fragments (`code/out/results/table_b1.tex`, `table_cg.tex`), decimal comma, times in seconds and speed-ups to three significant digits (v2.2, the measured speed-ups lie between 0,001 and 0,1, where two decimals would print 0,00 or 0,01). One row per mesh, with the real N and nnz. Columns for the B1 table, N, then LU `t_setup`, `t_solve`, `t_total`, then Jacobi `t_total`, `s`, status, then Gauss-Seidel the same three. `s` is „nie dotyczy" for failed runs, and the status column shows the status of the run (`converged`, `max_iter`, `stagnated`, `diverged`, `breakdown`). Times of failed runs are footnoted as time to abort. **Compact tables (v2.4, user decision of 2026-11-30).** On the final deck the B1 table shows N, LU `t_setup`, `t_solve`, `t_total`, then `t_total` and `s` for Jacobi and Gauss-Seidel, without the nnz and status columns, and the slide states once that every run converged. The CG table shows N, iterations, `t_total`, the final η and the status. The slides build both tables from the per-cell macros of `basic.tex` and `cg.tex`, so no number is typed by hand and the program stays unchanged. `table_b1.tex` and `table_cg.tex` are still written by the program and shipped.

## Part 2. Requirements from the lecturer's PDFs

### Projekt_2.pdf, Table 1 (p. 2)

- Group A (0,5 pts). Temperature maps A1 and A2, the starting variant and the own variant, with a common color scale. (`Projekt_2.pdf` p. 2, Table 1 row A)
- Group B (1,0 pts). Time chart B1 showing the solution time of the matrix equation as a function of N for the LU, Jacobi and Gauss-Seidel methods. (`Projekt_2.pdf` p. 2, Table 1 row B)
- Group B. The axis scale is of your choice, linear or logarithmic. (`Projekt_2.pdf` p. 2, Table 1 row B)
- Group B. Attach a table with the setup, solution and total times for LU, the total times of the iterative methods and the speedups relative to LU. (`Projekt_2.pdf` p. 2, Table 1 row B)
- Group C (1,0 pts). Iteration chart C1 showing the number of iterations needed to solve the matrix equation with the Jacobi and Gauss-Seidel methods as a function of N. (`Projekt_2.pdf` p. 2, Table 1 row C)
- Group C. State the values of the iteration stopping thresholds. (`Projekt_2.pdf` p. 2, Table 1 row C)
- Group D (1,0 pts). Residual chart D1 showing the relative residual norm as a function of the iteration number for the largest examined size of the matrix A. (`Projekt_2.pdf` p. 2, Table 1 row D)
- Group D. The iteration axis is linear and the axis of the relative residual norm is logarithmic. (`Projekt_2.pdf` p. 2, Table 1 row D)
- Group D. Mark the iteration stopping threshold and state after how many iterations the accuracy criterion was met. (`Projekt_2.pdf` p. 2, Table 1 row D)

### Projekt_2.pdf, sec. 5.1 (p. 4)

- On charts B1 and C1 mark failed runs with a separate symbol and state their status. Describe their time and the number of iterations performed as values up to the interruption of the computation, not up to obtaining a solution. (`Projekt_2.pdf` p. 4, sec. 5.1)
- Prepare the charts on the basis of your own measurements. Label the axes, units, methods and variants and use consistent legends. (`Projekt_2.pdf` p. 4, sec. 5.1)

### Projekt_2.pdf, sec. 5.2 to 5.5 (p. 4)

- Present the temperature distribution for the starting structure (A1) and the modified structure (A2), with a common color scale. (`Projekt_2.pdf` p. 4, sec. 5.2)
- Describe the change of geometry and the intended effect. (`Projekt_2.pdf` p. 4, sec. 5.2)
- State the values of the thermal measures for both variants and the improvement achieved, if any, e.g. the temperature change at a selected point. (`Projekt_2.pdf` p. 4, sec. 5.2)
- For your own problem compare two own variants. (`Projekt_2.pdf` p. 4, sec. 5.2)
- For at least four values of N measure the running time of the LU, Jacobi and Gauss-Seidel methods. (`Projekt_2.pdf` p. 4, sec. 5.3)
- For LU state separately the setup time t_setup (including the factorization), the time t_solve of solving the triangular systems and their sum t_total,LU = t_setup + t_solve. When measuring the cost of a single solve, repeat the factorization as well. (`Projekt_2.pdf` p. 4, sec. 5.3)
- For the Jacobi and Gauss-Seidel methods state the total times t_metody, covering the setup and the iterations. The division of these times into stages and a detailed discussion of the setup cost are optional. (`Projekt_2.pdf` p. 4, sec. 5.3)
- To increase the accuracy of the measurement the computations may be performed many times and the median then determined. (`Projekt_2.pdf` p. 4, sec. 5.3)
- Attach to the chart a table of times and speedups. For each mesh and iterative method calculate s_metody = t_total,LU / t_metody. (`Projekt_2.pdf` p. 4, sec. 5.3)
- A value s > 1 means that the method is faster than LU, and s < 1 means slower. For LU take s_LU = 1. (`Projekt_2.pdf` p. 4, sec. 5.3)
- Compare the same system, precision and runs without saving the history. (`Projekt_2.pdf` p. 4, sec. 5.3)
- State the speedup only for results that meet the adopted accuracy requirements, also for the reference LU. For a failed attempt enter „nie dotyczy" instead of interpreting the time to interruption as a speedup. (`Projekt_2.pdf` p. 4, sec. 5.3)
- Do not include in the measurement of the time of determining the solution the time of mesh generation, building the FEM problem, plotting or printing of results. (`Projekt_2.pdf` p. 4, sec. 5.3)
- Collect the residual history for D1 in a separate call of the computations. (`Projekt_2.pdf` p. 4, sec. 5.3)
- On one chart B1 present the total time of determining the solution as a function of N, with a separate series for each method. (`Projekt_2.pdf` p. 4, sec. 5.3)
- Choose the axis scale so that the comparison is legible. (`Projekt_2.pdf` p. 4, sec. 5.3)
- For the Jacobi and Gauss-Seidel methods record the number of iterations needed to reach the required accuracy of the solution on each of the four meshes. (`Projekt_2.pdf` p. 4, sec. 5.4)
- On chart C1 present the number of iterations as a function of N, with separate series for the Jacobi and Gauss-Seidel methods and with information about the adopted iteration stopping thresholds. (`Projekt_2.pdf` p. 4, sec. 5.4)
- For the largest examined N record the values of η_j in successive iterations of the Jacobi and Gauss-Seidel methods, according to (2). (`Projekt_2.pdf` p. 4, sec. 5.5)
- On the common chart D1 use a linear axis of the iteration number and a logarithmic axis of the relative residual norm. (`Projekt_2.pdf` p. 4, sec. 5.5)
- Mark the iteration stopping thresholds and indicate after how many iterations the adopted criterion was met. (`Projekt_2.pdf` p. 4, sec. 5.5)
- If a solution of the required accuracy was not obtained, state the number of iterations performed and the termination status. (`Projekt_2.pdf` p. 4, sec. 5.5)
- Discuss the observed differences in the course of convergence. (`Projekt_2.pdf` p. 4, sec. 5.5)

### Projekt_2.pdf, Table 3 (p. 5)

- Chart of the computation time against N for four meshes. You may extend chart B1 with an additional method. (0,5 pts) (`Projekt_2.pdf` p. 5, Table 3 row 2)
- Present the course of the relative residual norm as a function of the iterations for one mesh (the largest recommended, logarithmic value axis), with a comparison to the Jacobi and Gauss-Seidel methods. (0,5 pts) (`Projekt_2.pdf` p. 5, Table 3 row 3)

### zasady_zaliczenia_projektu_v1.pdf, readability and format (p. 5)

- Text, formulas, axis descriptions and legends must be legible from the audience's place. (`zasady` p. 5, sec. 6.1)
- Take care of a consistent hierarchy of font sizes, contrast against the background, margins and distinct lines and markers. (`zasady` p. 5, sec. 6.1)
- It is worth distinguishing the data series also by line style or symbol shape. (`zasady` p. 5, sec. 6.1)
- High screen resolution does not replace sufficiently large lettering. (`zasady` p. 5, sec. 6.1)
- Importing charts in a vector format, e.g. PDF, is recommended, preserving vectors and sharpness when scaling in the final presentation. (`zasady` p. 5, sec. 6.1)
- Screenshots of charts should be avoided. (`zasady` p. 5, sec. 6.1)
- Before submission check the PDF in full-screen mode for legibility, cropping, overlapping of content and display of symbols. (`zasady` p. 5, sec. 6.1)
- Fonts should be embedded in the file. (`zasady` p. 5, sec. 6.1)
