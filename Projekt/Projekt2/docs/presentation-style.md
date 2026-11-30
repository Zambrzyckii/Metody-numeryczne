# Presentation visual style

> Literal extract of `PROJECT_BRIEF.md` v2.7, sections 3.1 to 3.5, 3.7 and 3.8. Section 3.6 (chart style) lives in `docs/requirements-charts.md`, and the heading below points there. Edit the brief first, then regenerate this file (brief 5.2).

### 3.1 Principles

- **Assertion-evidence.** The frame title is a full-sentence claim of at most two lines. The body is the evidence for that claim, which on this deck is a chart, a table, an equation, a short list or a verbatim quote. Topic-only titles are not allowed on content slides.
- **One message per slide.** If a slide needs two claims, it becomes two slides.
- **Text budget.** Equation slides have at most three displayed equations and a symbol legend of at most four lines, plus at most three short bullets. Result slides (chart or table) have at most two short sentences under the evidence. Other slides have at most four bullets. No paragraphs anywhere. **Compact final deck (v2.4, user decision of 2026-11-30).** The algorithm part is covered by about twelve earlier talks and the lecturer wants the time spent on the experiment and the AI setup. Intro slides 2 to 5 therefore carry one simplified formula each, a one-line symbol legend and at most one line of text, keeping only what `Projekt_2.pdf` s. 3, p. 4 requires (the LU idea, the iteration formula, old or updated values, the convergence condition, symbols explained). Result and CG slides carry a firm conclusion title, the evidence (chart or small table) and at most two short sentences or bullets that hold only the key numbers. A scored element of 1.2 is shortened, never removed. Slide 10 of v2.3 (final η table) is removed, the final residuals appear in one conclusions bullet, and the deck has 23 slides. **AI part trimmed (v2.5, user decision of 2026-11-30).** Slide 20 of v2.4 (second AI error, the macro formatter) and slide 22 (reviewer definition, criteria and review prompt) are removed without merging, so the deck has 21 slides and the error report keeps two slides. This overrides the rule above that a scored element is never removed. Before the change the user was told that `zasady` p. 5, sec. 6.3 asks for slides with the reviewer description and the review prompt and that `zasady` p. 2, sec. 4, condition 7 makes the review slides mandatory, and chose removal anyway. The risk is logged and named at the stop. **Plain-language final deck (v2.6, user decision of 2026-11-30).** The title slide carries one plain sentence on what the project does. Slides outside the AI part name no library, function, file or structure identifier (no SuperLU, no SciPy call, no `bridge_1`) and explain results in plain words. The Jacobi convergence condition is one plain sentence that keeps ρ(G_JA) < 1 and says that the error shrinks by about the factor ρ per iteration, so ρ near 1 means slow convergence. Bracketed asides on slides 5, 12 and 16 are removed. Slide 13 loses the preconditioner bullet (slide 16 still says „Bez preconditionera”) and κ moves into the symbol legend. Slide 7 no longer says „Wspólna skala kolorów”, because the single colour bar shows it, and slide 15 no longer says that the iteration axis is logarithmic. Because the chart titles no longer give N, the titles of the D1 and D1_CG slides start with „Przy N = ...”. Slide content is centred vertically and horizontally (a bullet list is a centred block with left-aligned items), and frame titles stay left-aligned. Sparse slides fill the space with larger type so that the content takes about two thirds of the height between the title rule and the footline, body text, symbol legends, single sentences and tables up to `\large`, displayed equations up to `\huge`, verbatim blocks up to `\small`. This overrides the font-size list of 3.3 and 2.7 for the final deck. `\scriptsize` and `\tiny` stay banned, and charts keep their native size. **Plain AI part (v2.7, user decision of 2026-11-30).** Slides 17 to 20 use the same plain language. The brief is called „plan projektu” on the slides, and slide 17 no longer says that the author approves the result at one stop. The prompt slide explains in at most four short lines what happened because of the prompt and why it mattered. The two AI error slides tell each field („Co się stało”, „Jak to wykryto”, „Jak naprawiono”) in two or three short everyday sentences that a listener without the project context follows at once, and their titles say the error plainly. Facts stay as logged, including the orchestrator's share in the cold-start error and the remaining spread of single LU timings.
- **Length.** About 8 minutes (`zasady` s. 4, p. 6.1). This deck has about 22 slides, at most 24 (1.7). The talk takes 7 to 8 minutes and concentrates on one AI experience, the key observation of the review and the main results. Detail slides are marked in the speaker plan, not on the slide.
- **Writing rules for slide text.** Polish. A plain hyphen for ranges and symbol legends. No long or medium dashes as sentence breaks. No semicolons. No colon inside a sentence (short labels at the start of a line, such as "Co się stało", are fine). No arrows, no emoji. Quotation marks „…". Decimal comma in numbers. The same rules apply to the orchestrator's own prose in the log, the plan and chat replies.
- **Third source for review criteria.** The presentation guides in `zasady` s. 6, p. 7 (Naegle, Doumont, Penn State assertion-evidence checklist and others). The principles above come from these guides' titles and descriptions. The guides themselves have not been reviewed in detail.

### 3.2 Palette

`slides/common/mnstyle.sty` is copied unchanged from Projekt 1 and keeps its definitions. Colours come from the lecturer's own materials (measured in Projekt 1). Background is white. The definitions are the following.

```latex
\definecolor{mnPrimary}{HTML}{173D56}
\definecolor{mnText}{HTML}{182A3B}
\definecolor{mnMuted}{HTML}{4E6B7E}
\definecolor{mnBuy}{HTML}{00856A}
\definecolor{mnSell}{HTML}{C13F4B}
\definecolor{mnBuyLight}{HTML}{6EB9AA}
\definecolor{mnSellLight}{HTML}{DB9198}
\definecolor{mnSignal}{HTML}{C26A1A}
\definecolor{mnPrice}{HTML}{9AA5B1}
\definecolor{mnGrid}{HTML}{DCE3E8}
```

- **Text.** Text uses only `mnText`, `mnPrimary`, `mnMuted`, `mnBuy` and `mnSell` (contrast of at least 4.5:1). Frame titles `mnPrimary`, body `mnText`, footer and source lines `mnMuted`, the rule under the title `mnGrid`.
- **Method roles in charts (new, defined once, in `code/study/style.py` and used for every chart).** The role decides the colour, the line style and the marker, so a series is recognisable also without colour (`zasady` s. 5, p. 6.1, says „Serie danych warto rozróżniać także stylem linii lub kształtem symbolu").

| Series | Colour | Line | Marker |
|---|---|---|---|
| LU | `mnPrimary` | solid | circle |
| Jacobi | `mnMuted` | dashed | square |
| Gauss-Seidel | `mnSignal` | dash-dot | triangle up |
| CG | `mnSell` | dotted, 1.8 pt | diamond |
| Stopping threshold and iteration limit | `mnText` | thin dotted | none |
| Grid, excluded or shaded ranges | `mnGrid` | solid | none |
| Failed run (status other than converged) | colour of its method | none | cross (x), larger than the success marker, with the status written next to it |

  The four method colours were chosen by the orchestrator when writing this brief. The check was the CIE Lab distance between each pair after simulating normal vision, deuteranopia, protanopia and tritanopia, with the Machado (2009) matrices typed from memory. This is an **assumption**, not a verified result. The smallest pairwise distance was about 19 (Gauss-Seidel against CG under tritanopia), the next about 20 (LU against Jacobi under every vision type, where lightness and the different marker and line style carry the distinction), and the others were above 24. If the session wants to confirm it, it repeats the computation and logs it. Marker and line style stay in any case.
- **Maps.** A1 and A2 use `viridis`, as the starter's own figure does (`fem/visualization.py`), with one shared scale (3.6). The colour map is the only colour set outside the table above.
- **Not used.** `mnBuy`, `mnBuyLight`, `mnSellLight`, `mnPrice` (roles from the MACD charts of Projekt 1). No colour outside this section is used.
- The header comment of `mnstyle.sty` says "Projekt 1 (MACD)". It is kept by user decision (1.7). It is not a finding.

### 3.3 Typography

- Engine `pdflatex` with `[T1]{fontenc}`, `[polish]{babel}`, `lmodern` and `tgheros` as the sans family (all in `mnstyle.sty`). Mathematics in Latin Modern serif.
- Class options `\documentclass[t,aspectratio=169,11pt]{beamer}`.
- Frame title `\large`, bold, `mnPrimary`. Body `\normalsize`. Footer, source lines, symbol legends on equation slides, tables and verbatim blocks `\footnotesize` (the smallest allowed). `\scriptsize` and `\tiny` are not allowed.
- Polish typography with a decimal comma in running text and in tables. Equations use `\mathbf` for matrices and vectors (1.8).

### 3.4 Slide layout

- **Base.** The default Beamer theme stripped of decoration, with `mnstyle.sty`. No external Beamer theme, so no external source needs a mention.
- **Frame title.** Left-aligned, `mnPrimary`, a thin `mnGrid` rule under it.
- **Footline.** Only `\insertframenumber\,/\,\inserttotalframenumber` on the right, in `mnMuted` and `\footnotesize`. This "n/N" number is mandatory (`zasady` s. 2, p. 4, warunek 6). The author's name appears on the title slide only.
- **Margins.** 8 mm left and right. Navigation symbols are off.
- **Title slide.** Topic, author, „Prezentacja końcowa", course name and date (1.7, slide 1). No logo, no background image.
- **No overhead slides.** No agenda, no section dividers, no "Dziękuję" or "Pytania?" slide.

### 3.5 Slide types

These are the only allowed layouts.

| Type | Content |
|---|---|
| Title | as in 3.4 |
| Equation | claim title, at most three displayed equations numbered as in `Projekt_2.pdf` where a number exists, symbol legend of at most four lines, at most three short bullets, an optional source line in `\footnotesize` |
| Chart | claim title, one chart PDF at full text width included at its native size, at most two short sentences under it. A stacked pair (two panels sharing the x range) counts as one chart |
| Table | claim title, one `booktabs` table in `\footnotesize` whose values come from a fragment in `code/out/results/` via `\input`, at most two short sentences or one `\footnotesize` conditions line under it |
| Conclusions | claim title, at most four bullets, each with a number from a macro and its scope |
| AI work | claim title, at most four bullets |
| Prompt | claim title, prompt excerpt in a `Verbatim` block of at most 10 lines (English, ADR-5), result and evaluation in two lines |
| AI error | claim title, fields „Co się stało", „Jak to wykryto", „Jak naprawiono", one error per slide |
| AI declaration | claim title and the verbatim declaration from `zasady` s. 4, p. 5.3 in masculine form, nothing else |
| AI review | claim title, reviewer definition with criteria and a prompt excerpt, or the verbal grade with the score shown as `N / 10` and the iteration line |

### 3.6 Chart style

See `docs/requirements-charts.md`, which holds section 3.6 of the brief verbatim together with the chart requirements of `Projekt_2.pdf` pp. 2-5. It is part of this style guide.

### 3.7 Banned (anti-slop list)

The reviewer treats any occurrence as a finding of at least *minor* severity.

- **Imagery.** Icons, emoji, clipart, stock photos, AI-generated images, logos, decorative shapes, background images, screenshots of code, terminals or charts.
- **Motion.** Animations, transitions, `\pause`, overlays, `\only` and `\uncover` reveals.
- **Decoration.** Gradients, shadows, rounded or shaded boxes, 3D charts, pie charts, seaborn or other preset chart styles.
- **Hard-coded values.** Any colour or font size not defined in 3.2, 3.3 and 3.6.
- **Unsourced content.** A number on a slide that does not come from `code/out/results/`, a theorem number, page reference or formula that is not in 1.8. A verbatim prompt quote is exempt. It reproduces the text logged in `docs/ai-log.md`, with cuts marked `[...]`. Definitions from `Projekt_2.pdf` are not results.
- **Weak titles.** A topic-only title on a content slide (the AI-declaration title is the one allowed exception).
- **Conclusions without numbers.** A conclusion on slides 12 and 15 that is not backed by a number shown in the deck (`Projekt_2.pdf` s. 4, p. 5.6).
- **Writing.** Marketing or hype vocabulary, exclamation marks, rhetorical questions, filler sentences, and every item of the writing rules in 3.1.
- **Unfinished work.** Placeholder text, `TODO`, `???`, a provisional grade shown as final, or overfull and underfull boxes in the build.
- **Overclaiming.** A statement about the AI work or about how something was checked that is stronger than the log supports. A sentence about checking must say which items were checked by command and which by viewing the pages (finding of P2W iteration 1).

### 3.8 Verification

| Check | How | Who |
|---|---|---|
| Compiles cleanly | `make` without errors, **0 overfull, 0 underfull, 0 LaTeX warnings** in the log of the final pass (`grep -c -e Overfull -e Underfull -e Warning main.log` prints 0) | `latex-assistant`, then the orchestrator repeats it |
| Every page viewed | `pdftoppm -r 80 -png main.pdf <dir>/p` after **each** build, every PNG opened and looked at | orchestrator, PNG paths passed to the reviewer |
| Fonts embedded | `pdffonts main.pdf` shows `emb yes` on every row, and the same for each chart PDF (`zasady` s. 5, p. 6.1) | orchestrator, output passed to the reviewer |
| Vector charts | `pdfimages -list main.pdf` lists no images, and none of `code/out/charts/*.pdf` contains one | orchestrator |
| Chart size | `pdfinfo` page size of each chart equals the size in 3.6 (within 0.5 mm) and the slide includes it without scaling | orchestrator |
| Chart content | each chart PDF rendered with `pdftoppm -r 110` and looked at. Axes, units, legend, thresholds, failed-run markers, shared colour scale | orchestrator, PNG paths passed to the reviewer |
| Slide count | `pdfinfo main.pdf` pages equals the number of frames and the footline reads n/N on all of them | orchestrator |
| Numbers on slides | every number in `pdftotext` of the PDF is either a macro value from `code/out/results/*.tex`, a definition from 1.2 or 1.8, or inside a verbatim prompt quote (throwaway one-liner, not committed) | orchestrator |
| Prompt quotes verbatim | each `Verbatim` fragment, whitespace normalised and split at `[...]`, occurs in order inside the logged prompt | orchestrator (throwaway one-liner, not committed) |
| Content against sections 1 and 3 | full review | `presentation-reviewer` |
| Full-screen view | readability, cropping, overlaps (`zasady` s. 5, p. 6.1) | the user, at the single stop |
