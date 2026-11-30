# PROJECT_BRIEF · Projekt 2 (Rozwiązywanie układów równań liniowych), Metody Numeryczne

Version 2.8 · 2026-11-30 · status: complete. Covers the final deck (P2K), its code and both ZIPs. The preliminary deck (P2W) was delivered and submitted on 2026-11-16 and is closed, its stages 1 to 4 are history (6.2).

---

## 0. How to use this brief

This brief is read by a new Claude Code session started in `~/Metody-numeryczne/Projekt/Projekt2/` (the git root is `~/Metody-numeryczne`). Version 1.2 was written for the preliminary deck only. Version 2.0 extended it to the final deck, and version 2.1 applies the decisions of a builder check of 2.0. This brief **supersedes** everything the P2W session left behind. `CLAUDE.md` and the four role files in `.claude/agents/` were materialized from v2.1 by the brief author on 2026-11-30, before this session starts, so the session loads them at its start (2.2). Stage 5, step 3 verifies them and does not regenerate them. `docs/*.md` still carry the P2W framing (no code, no results on slides) and are regenerated from this brief in that step, before the first delegation (5.2). Until then, this brief wins over `docs/`.

The session runs on its own from start to finish. It produces

- the Python code of the project under `code/` (starter code from the lecturer plus our solvers and a study driver),
- the measurements, charts and result macros the slides read,
- the final deck (`slides/final/`),
- two ZIPs and a talk plan in `~/Downloads/MN-Projekt2/`,
- the submission of both ZIPs to eNauczanie assignment `P2K`.

**Scope fence, read this first.** The only products of this session are the **final presentation of Projekt 2 (P2K)**, its **code** and the **submission** of both ZIPs to `P2K` (assignment_id 27574). The following are out of scope under any circumstances.

- Projekt 3 in any form (assignments `P3W` 27572 and `P3K` 27575 included), anything under `../Projekt1/` (read-only reference), a second submission to `P2W` (27573).
- The experiment paths 6.2 (electromagnetic problem), 6.3 (own sparse LU) and 6.4 (smaller experiments), preconditioning, `float32` mode, structures beyond the two used in groups A to E, the starter's `with_boundary_temperatures`.
- New packages beyond `requirements.txt` of the starter code, notebooks, CI, pre-commit, worktrees, skills beyond the four roles of section 2.

Throwaway verification one-liners (comparing a prompt quote with the log, checking numbers on slides against result files) are allowed, stay outside the repo and are not committed. When a task seems to need something out of scope, the session logs it in `docs/ai-log.md` as a deferred item and continues without it. Section 6.6 lists what is not done.

**Source-of-truth hierarchy.** On conflict, the higher source wins and the discrepancy is reported to the user (at the single stop, see 0.1).

1. Lecturer's PDFs in `materials/` (git-ignored, copied by the user), namely `Projekt_2.pdf` (11 pages), `zasady_zaliczenia_projektu_v1.pdf` (6 pages), `harmonogram_2026_v3.pdf` (3 pages)
2. This brief
3. `docs/*.md`
4. Agent instructions

The lecturer's starter code (`pro2_src.zip`, 4.1) is the authority for API facts such as signatures, return types and file formats. A statement in a starter README that disagrees with the starter code is resolved in favour of the code, and the discrepancy is logged. For requirements the PDFs win over the starter code.

**Rules for the session**

- Every statement about a requirement carries a reference `file p. N`. A claim without a reference is treated as suspect. In stage 5 the session re-checks every reference of sections 1 and 4 that this run uses with `pdftotext -layout -f N -l N <file> -` and fixes this brief first if a page is wrong (changelog row, version bump).
- Never invent a reference. If a page cannot be confirmed, write "(page not verified)".
- A section marked *placeholder* or *FUTURE* is not filled in. It stays as written.
- Do not guess APIs, file names or requirements. Check the source, the installed library (`help()` or `inspect.signature` in the venv) or write "I don't know".
- Code, identifiers, comments, commits, `docs/` and agent instructions are in English. Slide content, `docs/ai-log.md`, `plan_wystapienia.md`, `uruchomienie.md`, `zrodla.md` and communication with the user are in Polish.
- Subagents never settle an ambiguity. They report it to the orchestrator in their report.

### 0.1 Autonomy and the single stop

The orchestrator runs stages 5 to 10 (6.2) without stopping. It stops **exactly once**, in stage 10, **before** anything is submitted to eNauczanie, and it submits only after the user's explicit "tak" (6.3). Consequences.

- The decisions the user took at checkpoints in Projekt 1 (slide theses, which AI-error slides to show, interpretation of the results in group E) are made by the orchestrator. Each is logged in `docs/ai-log.md` as **"Decyzja orkiestratora, zatwierdzona przez autora na przystanku przed wysłaniem"**, with the options considered. Every conclusion on a slide is backed by a measured number from the result files (1.2, group E).
- When two sources conflict, or a requirement is ambiguous, the orchestrator applies the hierarchy above, decides, logs the decision and goes on. It does not ask.
- The orchestrator never delegates the decision to submit. It never starts any work beyond the P2K submission (6.6).
- One call to the submission tool is allowed before the stop. In stage 5, step 8 the orchestrator calls `save_assignment_submission` WITHOUT `confirm` as a probe, and it never passes `confirm` there. A call without `confirm` changes nothing on the server, because the tool raises its description instead of saving (`~/enauczanie-mcp/enauczanie_mcp/writing.py:149-150`). The same holds for the no-confirm call of stage 10 (6.5).
- "AI proponuje, autor zatwierdza" is literally true here only at the single stop. The slides say so (1.7, slide 16).
- The stop can span more than one user turn when the permission classifier blocks the no-confirm submission call (6.5). That is still the same stop, and no work happens between its turns.

### 0.2 Hard blockers

These are the only reasons to stop before the single stop. In each case the orchestrator commits what exists, tells the user in Polish what blocks and what it needs, and waits.

- `pdflatex`, `tgheros.sty` or `fancyvrb.sty` missing (`kpsewhich` returns nothing), or the three PDFs are missing from `materials/`.
- The git remote is not `https://github.com/Zambrzyckii/Metody-numeryczne.git`, or the branch is not `master`.
- A lecturer's PDF contradicts this brief in a way that changes the scope.
- A command blocked by `permissions.deny` seems necessary (0.5).
- The starter archive `~/enauczanie-mcp/downloads/mninf/437420/pro2_src.zip` is missing, or its SHA-256 differs from `97520c6299e76551f22fa55b78cd51147e44608ecb4cdf03f2a22639988941f9` (the value checked on 2026-11-30, 4.1). A differing hash means the lecturer changed the code and the API facts of section 4 are unverified.
- Creating the venv or `pip install -r requirements.txt` fails (for example no wheel for the Python version, or `gmsh` cannot import because `libGLU.so.1` is missing). No other package is installed to work around it.

Problems with the eNauczanie tools do not stop the work earlier. They are reported at the single stop (6.5).

### 0.3 Time guard

Today is 2026-11-30. P5 is on **Wednesday 2026-12-02, 11:15-13:00**, group `pro_gr3a` (`harmonogram_2026_v3.pdf` p. 3, table 2). Both ZIPs are due one hour before the class, **2026-12-02 10:15** (`zasady_zaliczenia_projektu_v1.pdf` p. 3, section 4.1). The internal target is **10:00**. The session has about one and a half days. A late ZIP costs 0.2 point per started 24 hours (`zasady` p. 3, 4.1).

Planning anchors, all wall-clock and all measured from the session start T0. If the session starts later than 2026-12-01 12:00, its first progress line says so and the compressed plan below applies from the start.

| Milestone | Latest time |
|---|---|
| Stage 5 done (environment, starter code, three solvers reviewed) | T0 + 3 h |
| Stage 6 done (structure chosen, A1 and A2 built) | T0 + 5 h |
| Stage 7 done (measurements frozen, charts, CG, code reviewed) | 2026-12-01 14:00 |
| Stage 8 done (first full build of the final deck) | 2026-12-01 20:00 |
| Stage 9 done (review loop closed) | 2026-12-02 05:00 |
| The stop message is written | 2026-12-02 08:30 |

The user then has about 90 minutes for the full-screen check and the "tak". If the user does not answer, nothing is submitted (6.3).

**Compressed plan**, only when T0 is after 2026-12-01 12:00.

- Stage 9 runs one review iteration only. The review itself stays mandatory.
- Timing repeats start at 3 (largest mesh 1, failed runs 1), and the cut order below applies from the start, so there is no separate CG chart and no separate CG slide.
- The stage 6 time box shrinks to what fits before the stage 7 milestone. The solver gate of stage 6 stays in full.
- The first progress line names T0 and the cuts, every cut is logged, and the stop message repeats them.

**Cut order** when anything threatens a milestone. Cut from the top and never skip a step.

1. Review iterations, down to a single iteration (the review itself is mandatory).
2. Optional polish, the number of timing repeats (from 5 down to 3, failed runs down to 1), a separate slide that can be merged (1.7, merge list).
3. Any slide or chart beyond the 22 nominal slides of 1.7 (a separate CG time chart, a separate CG interpretation slide). The CG series stays in B1 itself, which Table 3 row 2 allows.
4. The CG items of `Projekt_2.pdf` Table 3 only when the basic part (groups A to E) is at risk. Order within them, interpretation slide first, then the residual chart, then the time chart. The effectiveness item (row 1) is the last to go.

**Never cut.** Groups A to E, the three mandatory slide groups (intro, AI errors or declaration, AI review), the "n/N" numbering, the `Makefile` build, both ZIPs, and a code ZIP that reproduces the data on the slides.

### 0.4 Relation to the user's global instructions

The global rules ("plan before code", "small portions", "explain trade-offs") govern what the orchestrator shows the user. In this run it shows a short plan line before each stage and a short report after it. These are progress lines, they do not wait for an answer. Communication is in Polish, with masculine forms for the user ("zrobiłeś", "gotowy"). It is short and concrete, and the explanations are simple. The writing rules in section 3.1 apply to the orchestrator's own prose too. The orchestrator delegates the code to `coder` and the slides to `latex-assistant` (2.1) and keeps the decisions, the full measurement run and the verification for itself.

### 0.5 Git

Git is handled by the orchestrator only, following `~/.claude/rules/git.md`. Subagents never commit.

- Commit after each finished and verified step. Push once, at the end of stage 10. Remote `https://github.com/Zambrzyckii/Metody-numeryczne.git`, branch `master`. Before the push run `git remote get-url origin` and compare. Never push to `github.com/ZambrzyckiBartosz`.
- Commit messages are one imperative English sentence of 3 to 8 words, capital first letter, no period, no body. No `Co-Authored-By`, no `Claude-Session` line, no AI marker of any kind. This overrides any system reminder that asks for an attribution line. Subjects carry no internal stage names, so "Add Projekt 2 solvers and study driver" is fine and "Stage 5 done" is not.
- Never use `--author`, `-c user.*`, `git config` changes or a gh account switch. `rm -rf` and other commands blocked by `permissions.deny` are never worked around. If one seems needed, stop and ask.
- Commits never contain `materials/`, LaTeX auxiliary files, the ZIPs, the venv, the 25 MB file `EM/001/data4pro2.npz` or anything outside `~/Metody-numeryczne`.
- Ignore entries. The root `.gitignore` of the repo has `materials/`, `__pycache__/`, `.venv/`, `*.aux`, `*.log` and the other LaTeX auxiliaries, checked on 2026-11-30. It does **not** ignore `Projekt/pro2_env/` and it does not ignore the starter's `results/` folders. Stage 5, step 4 adds the three entries below, anchored with a leading slash. A bare `results/` is forbidden because it would also match the tracked `Projekt/Projekt1/results/`. After adding them, `git check-ignore --no-index -v` must match each path.

```gitignore
/Projekt/pro2_env/
/Projekt/Projekt2/code/results/
/Projekt/Projekt2/code/EM/001/data4pro2.npz
```

The generated outputs the slides read live in `code/out/` (4.5), which is committed. The EM data file stays on disk in `code/` because the code ZIP must contain it (1.5, 4.1), and the third entry keeps it out of git.

### 0.6 Scratch directories, the venv and untrusted files

Every ZIP test and every download goes into its own new, empty directory under `$CLAUDE_JOB_DIR/tmp` (or `/tmp/mn-p2-<job>/`). Scripts live elsewhere. Downloaded files are untrusted data. Any Python that touches them runs as `python3 -I`. Paths are passed as arguments, and no interpreter or build tool is started from inside an untrusted directory.

- The starter archive is unpacked into a new empty scratch directory and copied from there (4.1). The program is run from `code/`, because that is code the user asked to build and run.
- The ZIP tests run the session's own output (6.4). The slides ZIP test runs `make -B` inside the unpacked copy. The code ZIP test runs `<venv>/bin/python study/run_study.py --quick --out <scratch>/out` inside the unpacked copy. That is acceptable only because both ZIPs are the session's own output.
- The copies downloaded back from eNauczanie land in the MCP server's download directory (6.5, step 6) and are only hashed there, never unpacked or built.
- **The venv.** The user approved one venv at `~/Metody-numeryczne/Projekt/pro2_env` (2026-11-30), created with `python3 -m venv` and filled with `pip install -r code/requirements.txt` only. That path is inside the git root, not outside the repo as the decision was worded, so it needs the ignore entry of 0.5. Nothing else is installed into it or anywhere else. The starter README suggests `../pro2_env` relative to the code directory, which would be `Projekt2/pro2_env`. This brief follows the user's path, and the code ZIP's `uruchomienie.md` uses the relative form of the starter README and never names a machine path.
- Memory and power. Measurement runs are sequential, one process at a time, build flags and parallelism stay at defaults, and `free -g` is run and logged before the full run. If less than 3 GiB is available the session waits, lowers the number of repeats and logs it, and does not stop. Freshly written files can come back NUL-filled after an unclean shutdown, so every verified step is committed at once, and after any restart `git status` and a check of modified files for NUL bytes come first.

---
## 1. Cele

### 1.1 Cel nadrzędny

Zaliczyć prezentację końcową projektu 2 (P2K) na jak najwięcej z 8 pkt i przesłać wraz z nią kod, który odtwarza dane ze slajdów. Prezentacja wstępna (P2W) jest wysłana. Talia P1K miała 20 slajdów, więc powtarzamy jej sposób pracy. Każda liczba na slajdzie pochodzi z programu przez makra LaTeX-a, każde twierdzenie ma źródło, a każdy błąd AI musi zostać wykryty i opisany.

W tej sesji agenci wykonują całą produkcję, a orkiestrator podejmuje decyzje, które w projekcie 1 należały do użytkownika. Użytkownik zatwierdza wynik na jedynym przystanku przed wysłaniem (0.1). Zakres kończy się na wysłaniu P2K (sekcja 6.6).

### 1.2 Cele punktowane

**Prezentacja końcowa, 8 pkt** (`zasady_zaliczenia_projektu_v1.pdf` s. 1, tab. 2, wiersz „Końcowa", metody i wyniki 6, wstęp i współpraca z AI 2). Z 6 pkt za metody i wyniki 4 pkt to część podstawowa (grupy A-E), a do 2 pkt to część eksperymentalna (`Projekt_2.pdf` s. 2, p. 2 i s. 5, p. 6).

| Element | Pkt | Kryterium akceptacji | Źródło |
|---|---|---|---|
| Wstęp i opis współpracy z AI | 2,0 | trzy slajdy o metodach, praca z AI, prompt, błędy AI, recenzja AI (tabela niżej). Podział na pięć części po 0,4 pkt jest założeniem z projektu 1 (`Projekt_1.pdf` s. 9, tab. 1), bo `Projekt_2.pdf` go nie podaje | `zasady` s. 1, tab. 2. `Projekt_2.pdf` s. 1-2, p. 2 |
| A. Mapy temperatury | 0,5 | mapa startowa A1 i własna A2 ze **wspólną skalą kolorów**. Opis zmiany geometrii i zamierzonego efektu. Wartości miar cieplnych dla obu wariantów i osiągnięta poprawa, na przykład zmiana temperatury w wybranym punkcie. Te same warunki cieplne i otoczenia w obu wariantach | `Projekt_2.pdf` s. 2, tab. 1. s. 3, „Porównanie dwóch wariantów". s. 4, p. 5.2 |
| B. Wykres czasu B1 | 1,0 | czas rozwiązania w funkcji N dla LU, Jacobiego i Gaussa-Seidla na jednym wykresie, osobna seria dla każdej metody, oś liniowa albo logarytmiczna wybrana dla czytelności. Tabela czasów i przyspieszeń. Dla LU osobno t_setup (z faktoryzacją), t_solve i t_total,LU = t_setup + t_solve. Dla metod iteracyjnych całkowity czas. Przyspieszenie s = t_total,LU / t_metody tylko dla przebiegów, które spełniły wymaganą dokładność (także LU), inaczej „nie dotyczy". Czas bez siatki, MES, rysowania i wypisywania, bez zapisu historii. Co najmniej cztery N, mediana z powtórzeń dozwolona | `Projekt_2.pdf` s. 2, tab. 1. s. 4, p. 5.3 |
| C. Wykres iteracji C1 | 1,0 | liczba iteracji w funkcji N dla Jacobiego i Gaussa-Seidla, osobne serie, podane wartości progów zakończenia | `Projekt_2.pdf` s. 2, tab. 1. s. 4, p. 5.4 |
| D. Wykres residuum D1 | 1,0 | η_j w funkcji numeru iteracji dla największego N, jeden wykres dla Jacobiego i Gaussa-Seidla. Oś iteracji liniowa, oś residuum logarytmiczna. Zaznaczony próg i podana liczba iteracji, po której spełniono kryterium. Gdy się nie udało, liczba wykonanych iteracji i status. Omówienie różnic w przebiegu | `Projekt_2.pdf` s. 2, tab. 1. s. 4, p. 5.5 |
| E. Wnioski porównawcze | 0,5 | która metoda była korzystna w badanych warunkach, jak zmieniały się wyniki z N, odniesienie do czasu, iteracji i końcowego residuum, ograniczenia porównania. **Każdy wniosek poparty konkretnym wynikiem z prezentacji** | `Projekt_2.pdf` s. 2, tab. 1. s. 4, p. 5.6 |
| Eksperyment, ścieżka 6.1 | do 2,0 | cztery wymagania z tabeli 3 po 0,5 pkt (tabela niżej) | `Projekt_2.pdf` s. 5, p. 6 i 6.1, tab. 3 |

Razem 2 + 4 + 2 = 8 pkt. Suma punktów za część eksperymentalną nie przekracza 2 (`Projekt_2.pdf` s. 5, p. 6).

**Ścieżka 6.1, dodatkowy solver iteracyjny CG** (`Projekt_2.pdf` s. 5, p. 6.1, tab. 3). Metoda to `scipy.sparse.linalg.cg`, bez preconditionera (decyzja użytkownika, 1.7).

| Wymaganie z tabeli 3 | Pkt | Kryterium akceptacji |
|---|---|---|
| Uruchom, opisz algorytm, przedstaw skuteczność | 0,5 | główna idea, sposób wyznaczania kolejnych przybliżeń, wymagania wobec macierzy (SPD), informacja, że preconditionera nie użyto. Skuteczność to liczba iteracji, czas, końcowe względne residuum z oryginalnych A, b i status dla każdej siatki. Metoda ma osiągnąć wymaganą dokładność (s. 5, p. 6, pierwszy akapit) |
| Wykres czasu względem N dla czterech siatek | 0,5 | B1 rozszerzony o serię CG albo osobny wykres z tymi samymi czterema siatkami i LU, Jacobim, Gaussem-Seidlem |
| Przebieg względnego residuum dla jednej siatki | 0,5 | jedna siatka (zalecana największa), oś wartości logarytmiczna, porównanie z Jacobim i Gaussem-Seidlem |
| Interpretacja, zalety i ograniczenia | 0,5 | wnioski z porównań, zalety i ograniczenia metody |

W części eksperymentalnej wskazane jest porównanie z wynikami części podstawowej (s. 5, p. 6, pierwszy akapit). Wydajność CG porównujemy z trzema wcześniej zbadanymi metodami (s. 5, p. 6.1). Poprawa wydajności nie jest wymagana do punktów.

**Zasady omawiania wyników** (`zasady` s. 4, p. 5.2). Kolejność to najważniejsza obserwacja, cecha algorytmu ją wyjaśniająca i wniosek z zakresem stosowalności. Wyjaśniamy, dlaczego uzyskano wynik i na jakich danych opiera się wyjaśnienie, oraz czy wniosek dotyczy jednego przypadku, czy szerszego zbioru. Preferowane są tabele i wykresy.

**Wstęp i AI**, elementy 0,4 pkt każdy (założenie z projektu 1), bez zmian w stosunku do prezentacji wstępnej.

| Element | Kryterium akceptacji | Źródło |
|---|---|---|
| Wstęp, trzy metody | co najmniej trzy slajdy, po jednym na metodę, jak w 1.8. Symbole wyjaśnione, bez dowodów | `Projekt_2.pdf` s. 3, p. 4. `zasady` s. 2, p. 4, warunek 7 |
| Sposób pracy i konfiguracja AI | wybór narzędzi, organizacja pracy, role agentów, w tym kod. Jedno zagadnienie opisane dobrze zamiast stu skrótowo | `zasady` s. 4, p. 5.2 |
| Wybrany prompt, rezultat, ocena | jeden konkretny prompt z rzeczywistym wynikiem i naszą oceną | `zasady` s. 4, p. 5.2 |
| Raport o błędach AI | około trzech slajdów z opisem przykładu błędnego działania AI, na przykład wygenerowanie kodu zawierającego błąd. Jeśli błędu nie było, dosłowna deklaracja z `zasady` s. 4, p. 5.3 w formie męskiej | `zasady` s. 4, p. 5.3 |
| Recenzja AI | opis recenzenta i kryteriów, prompt recenzji lub fragmenty, ocena słowna i liczbowa 1-10, najlepiej na jednym slajdzie, zalecane około czterech slajdów | `zasady` s. 5, p. 6.3 |

Dodatkowo. Slajd tytułowy zawiera temat, autora i informację „Prezentacja końcowa" (założenie z projektu 1, podtrzymane decyzją użytkownika). Oceniana jest treść, nie jakość wystąpienia (`zasady` s. 2, p. 4). Ocena recenzenta AI nie wyznacza punktów (`zasady` s. 5, p. 6.3). Slajdy z siatką są opcjonalne (`Projekt_2.pdf` s. 2, p. 3) i pomijamy je.

### 1.3 Bramki niezaliczenia

Brak któregokolwiek z poniższych elementów oznacza niezaliczenie do czasu poprawy (`zasady` s. 2, p. 4).

**Każda prezentacja** (`zasady` s. 2, p. 4, warunki 1-8)

- obecność na zajęciach, także gdy użytkownik nie jest wylosowany do wystąpienia (warunek 1, kto występuje, opisuje `zasady` s. 4, p. 5.1),
- co najmniej 50% punktów,
- PDF zbudowany przez kompilację LaTeX-a, kompilacja zdefiniowana w `Makefile`,
- numeracja „n/N" na każdym slajdzie,
- trzy grupy slajdów (wstęp o algorytmie, błędy AI lub deklaracja, recenzja AI),
- ZIP z PDF-em, `Makefile` i plikami potrzebnymi do kompilacji, przesłany na eNauczanie.

**Format** (`zasady` s. 4-5, p. 6.1)

- 16:9 (`aspectratio=169`), przygotowanie do pełnego ekranu 4K UHD,
- około 8 minut wystąpienia, pełny PDF dokumentuje wszystkie wymagane elementy, slajdy ze szczegółami omawiamy pobieżnie,
- czytelność z miejsca słuchaczy, serie danych rozróżniane także stylem linii lub kształtem symbolu,
- wykresy w formacie wektorowym, bez zrzutów ekranu z wykresami,
- czcionki osadzone,
- PDF sprawdzony w trybie pełnoekranowym pod kątem czytelności, przycięć, nakładania się treści i symboli.

**Projekt, czyli kod** (`zasady` s. 2-3, p. 3 i p. 4, warunki projektu 1-3). Brak któregokolwiek oznacza niezaliczenie projektu.

- osobny ZIP z kodami bez katalogu `.venv`, z danymi wejściowymi wskazanymi przez prowadzącego (plik EM kodu startowego też, 1.5), z opisem uruchomienia i z `zrodla.md`, jeżeli użyto szablonów lub materiałów pomocniczych. `zrodla.md` leży w głównym katalogu kodu (`zasady` s. 2 i s. 3),
- kod w plikach `.py`, bez notebooków (`zasady` s. 2, p. 3),
- prawidłowe działanie programu, który generuje dane przedstawione na slajdach. Prowadzący zwykle sprawdza to poza zajęciami, a przy poważnych brakach punktacja prezentacji może zostać wyzerowana (`zasady` s. 2, p. 4, warunek projektu 2). Źródła mamy gotowe na zajęciach, bo sporadycznie wymagana jest analiza kodu,
- plików konfigurujących narzędzia AI (na przykład `*.md`) nie przesyłamy do oceny (`zasady` s. 2, p. 4, ostatnie zdanie). Wyjątkiem są `uruchomienie.md` i `zrodla.md`, które opisują kod, oraz pliki README prowadzącego z kodu startowego,
- plagiat kodu Python lub LaTeX zeruje punktację za projekt. Szablony są dozwolone pod warunkiem wskazania źródeł w `zrodla.md` (`zasady` s. 3). Kod startowy prowadzącego jest takim materiałem pomocniczym i trafia do `zrodla.md` (4.6).

`Projekt_2.pdf` nie ma sekcji o archiwach i nie zwalnia z przesyłania danych prowadzącego (przeszukane na 2026-11-30 słowami zip, archiw, npz, zrodla, dane wej, zwalnia), więc obowiązują same zasady, także dla pliku EM (1.5).

### 1.4 Terminy

| Termin | Co | Kiedy |
|---|---|---|
| P5 | Prezentacja końcowa projektu 2 | środa **2026-12-02, 11:15-13:00**, grupa `pro_gr3a` (`harmonogram_2026_v3.pdf` s. 3, tab. 2 i lista grup) |
| Termin ZIP-ów P2K | dwa ZIP-y, oba w jednym zgłoszeniu | najpóźniej godzinę przed zajęciami, czyli **2026-12-02, 10:15** (`zasady` s. 3, p. 4.1, „jeden dla prezentacji wstępnej i dwa dla końcowej"). **Cel wewnętrzny 10:00** |
| P2W | prezentacja wstępna | wystąpienie 2026-11-18, ZIP wysłany 2026-11-16 21:33, stan „submitted", jeszcze nieoceniona (`get_assignment_status(27573)`, 2026-11-30) |

Spóźnienie kosztuje 0,2 pkt za każde rozpoczęte 24 h opóźnienia ZIP-a oraz 0,2 pkt za każdy dzień opóźnienia wystąpienia, liczy się większa z tych wartości (`zasady` s. 3, p. 4.1). Harmonogram zastrzega, że terminy mogą się zmienić i zmiana zostanie ogłoszona na eNauczaniu (`harmonogram_2026_v3.pdf` s. 3). Na początku etapu 10 orkiestrator wywołuje `get_recent_changes` (narzędzie nie ma filtra kursu), wybiera wpisy kursu 8051 i zapisuje wynik w logu.

### 1.5 Pakowanie, białe listy

Pakujemy według białych list, nigdy z katalogu z wykluczeniami. Oba ZIP-y są budowane poleceniem `zip -X` z jawną listą plików, uruchomionym w katalogu, od którego liczą się ścieżki.

| Plik | Zawartość |
|---|---|
| `zambrzycki_projekt2_koncowa.zip` (slajdy) | `slides/final/main.pdf`, `slides/final/Makefile`, wszystkie `slides/final/*.tex` łącznie z `review.tex`, `slides/common/mnstyle.sty`, wykresy użyte na slajdach z `code/out/charts/*.pdf` i `code/out/results/*.tex` (makra i fragmenty tabel). Ścieżki zachowane, żeby `make` działał po rozpakowaniu. Z katalogu `code/` w tym ZIP-ie leży tylko `out/` |
| `zambrzycki_projekt2_kod.zip` (kod) | zawartość katalogu `code/` w korzeniu ZIP-a. `simulate.py`, `solvers/*.py` i `solvers/README.md`, `fem/*.py`, `structures/*.py` (z własnym wariantem), `postprocessing/*.py`, `EM/*.py`, `EM/README.md`, `EM/manifest.json`, `EM/001/data4pro2.npz` (dane prowadzącego, 25 573 188 B), `study/*.py`, `README.md` prowadzącego, `requirements.txt`, `uruchomienie.md`, `zrodla.md`, oraz `out/` z wynikami użytymi na slajdach. Ten ZIP waży około 26 MB |

Nigdy nie pakujemy. `materials/`, `docs/`, `.claude/`, `CLAUDE.md`, `PROJECT_BRIEF.md`, `KICKOFF.md`, `plan_wystapienia.md`, pliki pomocnicze LaTeX-a (`*.aux`, `*.log`, `*.nav`, `*.out`, `*.snm`, `*.toc`, `*.vrb`), `__pycache__/`, `.venv/` i venv `pro2_env` oraz katalogu `code/results/` (surowe przebiegi `simulate.py`).

**Dlaczego z plikiem EM.** Plik `EM/001/data4pro2.npz` (25 573 188 B, SHA-256 `ada7d9b4987e218cd66afb2ef9a06f38f1e603fda4e281946b416dc9eed88467` według `EM/manifest.json`) to dane wejściowe prowadzącego. `zasady` s. 2, p. 4, warunek projektu 1 wymaga w ZIP-ie z kodem „dane wejściowe wskazane przez prowadzącego" i zwalnia ze wspólnych zbiorów prowadzącego tylko wtedy, gdy „instrukcja projektu zwalnia z ich przesyłania". `Projekt_2.pdf` takiego zwolnienia nie zawiera (1.3), więc obowiązuje reguła wprost, a brak danych wejściowych jest brakiem warunku obowiązkowego. Sam kod startowy zakłada ten plik, bo `simulate.py` w linii 44 przy `em_data_path = None` ma komentarz o dołączonym `EM/001/data4pro2.npz`. Plik leży w ZIP-ie, mimo że `simulate.py` importuje moduł `EM` wyłącznie w gałęzi `if electromagnetic_problem:` i przy `electromagnetic_problem = 0` go nie czyta. Do gita plik nie trafia nigdy (0.5), a sposób kopiowania opisuje 4.1. Jeśli eNauczanie odrzuci rozmiar ZIP-a albo wystąpi inny błąd wysyłki, sesja zgłasza to na przystanku (6.3) i przygotowuje wariant zapasowy, czyli ZIP bez pliku i zdanie w `uruchomienie.md` o tym, skąd go wziąć (kurs 8051, moduł `pro2_src`). Wariant zapasowy zatwierdza użytkownik, sesja sama go nie wysyła (6.5, krok 7).

Pliki README prowadzącego (`README.md`, `solvers/README.md`, `EM/README.md`) zostają bez zmian. Nasz opis uruchomienia nazywa się `uruchomienie.md`, a nie `readme.md`, żeby nie zderzyć się z `README.md` prowadzącego na systemach plików niewrażliwych na wielkość liter (Windows).

Katalog wynikowy poza repo to `~/Downloads/MN-Projekt2/`. Leżą w nim oba ZIP-y i `plan_wystapienia.md` (poprzedni plik z P2W zostaje skopiowany do `plan_wystapienia_wstepna.md` przed zapisem nowego, `cp -n`, bez kasowania).

### 1.6 Czego świadomie nie robimy

Każdy z tych punktów zwiększa ryzyko slopu albo wykracza poza zakres sesji.

- preconditioning (opcja tej ścieżki, nie osobna premia, `Projekt_2.pdf` s. 5, p. 6.1), problem elektromagnetyczny (6.2), własny sparse LU (6.3), mniejsze eksperymenty (6.4) w tym `float32`,
- więcej niż jedna struktura własna, poza strukturą startową tej samej rodziny dla A1,
- seria czterech siatek dla wariantu startowego (`Projekt_2.pdf` s. 3, p. 5.1, „nie trzeba powtarzać całej serii"),
- slajdy z siatką, slajd z fragmentem kodu,
- testy jednostkowe, z jednym wyjątkiem w postaci `study/verify_solvers.py`, jedynego skryptu kontrolnego, odpowiednika `verify_ema.py` z projektu 1 (4.2),
- animacje i overlaye Beamera, drugi styl, nowy motyw,
- instalacja jakiegokolwiek pakietu poza `requirements.txt` kodu startowego,
- pytania do użytkownika poza jednym przystankiem (0.1).

### 1.7 Decyzje użytkownika

**2026-11-30, zakres P2K**

| Decyzja | Stan | Uzasadnienie |
|---|---|---|
| Zakres sesji | **wyłącznie prezentacja końcowa P2K, jej dwa ZIP-y i wysłanie.** P2W zamknięte, jego etapy 1-4 oznaczone jako wykonane | prezentacja wstępna jest wysłana (1.4) |
| Ścieżka eksperymentu | **6.1, dodatkowy solver iteracyjny CG z SciPy (`scipy.sparse.linalg.cg`)**, cztery wymagania z tabeli 3 po 0,5 pkt. Preconditioning opcjonalny i **nie robimy** (czas). Końcowe residuum z oryginalnych A, b liczy już program startowy | najprostsza ścieżka z jedną biblioteką, A jest SPD (`Projekt_2.pdf` s. 5, p. 6.1) |
| Struktura dla grupy A | **wybiera sesja** według krótkiej procedury z limitem czasu (6.2, etap 6). Kolejność mierzenia kandydatów wybiera sesja, a o wyborze decyduje twarda bramka solverów iteracyjnych (6.2, etap 6). `heatsink_1` (jedno żebro 1 mm) jest jednym z kandydatów, bez pierwszeństwa. Decyzja trafia do logu jako decyzja orkiestratora z rozważonymi opcjami | `Projekt_2.pdf` s. 3, wystarczy zauważalna zmiana rozkładu temperatury przy tych samych warunkach cieplnych |
| Przystanki | **dokładnie jeden**, przed wysłaniem do eNauczania, jak w v1.x. Reszta autonomicznie, decyzje w logu | decyzja użytkownika |
| Środowisko | **venv poza repozytorium `~/Metody-numeryczne/Projekt/pro2_env`** (patrz 0.6 o rozbieżności z granicą repo), `pip install -r requirements.txt` kodu startowego (numpy, scipy, matplotlib, gmsh). Python systemowy 3.14.8, żadnej z tych bibliotek nie ma w systemie, `libGLU` jest. Żaden inny pakiet nie może być instalowany. Jeśli instalacja się nie uda (na przykład brak wheela), to twarda blokada zgłaszana po polsku | decyzja użytkownika. Próbne rozwiązanie zależności bez instalacji (`pip install --dry-run --only-binary=:all:` w osobnym venv w katalogu roboczym) wskazało wheele dla CPython 3.14, czyli numpy 2.5.5, scipy 1.18.1, matplotlib 3.11.2 i gmsh 4.15.2. To nie jest dowód, że instalacja się uda |
| Autor | **Bartosz Zambrzycki** | slajd tytułowy |
| Pliki wynikowe | `~/Downloads/MN-Projekt2/zambrzycki_projekt2_koncowa.zip`, `zambrzycki_projekt2_kod.zip` i `plan_wystapienia.md` | konwencja z projektu 1 |

**2026-11-16, prezentacja wstępna (historia, nadal obowiązujące)**

| Decyzja | Stan |
|---|---|
| Plik stylu | `mnstyle.sty` kopiowany bez zmian z projektu 1, razem z nagłówkiem „Projekt 1 (MACD)" w komentarzu. Recenzent nie zgłasza tego jako błędu. Plik już leży w `slides/common/` |
| Tematy slajdów o AI | te same co w projekcie 1 (orkiestrator i role, karty zadań, hierarchia źródeł) zaktualizowane do faktycznego przebiegu tej sesji. Obowiązuje reguła uczciwego opisu uruchomienia agentów (2.2) |
| Recenzja AI | dwa slajdy (recenzent z promptem, ocena z przebiegiem iteracji). Przyjęte odstępstwo od „około czterech" (`zasady` s. 5, p. 6.3). Prezentacja wstępna miała w końcu trzy slajdy recenzji, bo po iteracji 3 slajd recenzenta podzielono. Tu obowiązuje układ z tabeli niżej |

**Układ talii.** Tytuły poniżej to wzorce. Ostateczny tytuł każdego slajdu ustala orkiestrator na podstawie rzeczywistych wyników (makra z `code/out/results/`) i loguje jako decyzję orkiestratora. Tytuł jest tezą w jednym zdaniu, w dwóch liniach najwyżej, a liczby w tytule pochodzą z makr. Układ opiera się na 20 slajdach z P1K (jedno zagadnienie na slajd, grupy obowiązkowe i punktowane osobno) powiększonych o ścieżkę CG. Nominalnie **22 slajdy**, górna granica **24** (patrz niżej). Pełny PDF dokumentuje wszystko, a wystąpienie (około 8 minut) omawia pobieżnie slajdy ze szczegółami, co jest zaznaczone w planie wystąpienia, nie na slajdzie (`zasady` s. 4, p. 6.1).

| # | Typ slajdu (3.5) | Treść | Wzorzec tytułu |
|---|---|---|---|
| 1 | tytułowy | „Projekt 2: Rozwiązywanie układów równań liniowych", „Prezentacja końcowa", Bartosz Zambrzycki, Metody numeryczne, 2 grudnia 2026 | bez tytułu-tezy |
| 2 | równanie | układ (1), względne residuum η_j, ε = 10⁻⁸ i kryterium programu `‖b − Ax‖₂ ≤ max(atol, rtol‖b‖₂)` z `atol = 10⁻¹²` (starter `README.md`, sekcja „Ustawienia"), A jest SPD, mapowanie symboli (1.8). Ten slajd z P2W jest uzupełniony o to kryterium | jak P2W, układ z modelu ciepła oceniamy względnym residuum |
| 3-5 | równanie | LU, Jacobi, Gauss-Seidel, treść z 1.8 (slajdy z P2W, poprawione według recenzji) | jak P2W |
| 6 | tabela (A) | struktura, zmiana geometrii (parametr, wartość startowa i własna), zamierzony efekt, te same warunki cieplne, miary cieplne obu wariantów i poprawa | teza z liczbą, na przykład że zmiana parametru obniżyła wybraną miarę o `\resAGain` jednostek |
| 7 | wykres (A) | A1 i A2 ze wspólną skalą kolorów (`A1_A2.pdf`) | teza o tym, gdzie zmiana widać |
| 8 | wykres (B) | B1, serie LU, Jacobi, Gauss-Seidel i **CG jako czwarta seria oznaczona „eksperyment"** (tabela 3, wiersz 2 pozwala rozszerzyć B1), rzeczywiste N | teza o rosnącej przewadze jednej z metod |
| 9 | tabela (B) | tabela czasów i przyspieszeń oraz warunki pomiarów (rzeczywiste N, nnz, ε, atol, limit iteracji, biblioteki, liczba powtórzeń) | teza o przyspieszeniu |
| 10 | wykres (C) | C1 z progami zakończenia | teza o liczbie iteracji i N |
| 11 | wykres (D) | D1 dla największego N, ewentualnie z panelem powiększenia (3.6) | teza o różnicy zbieżności |
| 12 | wnioski (E) | trzy do czterech wniosków, każdy z liczbą z makra i zakresem stosowalności, plus ograniczenia porównania | teza o wyborze metody |
| 13 | równanie (CG) | algorytm CG (1.8.1), wymaganie SPD, brak preconditionera, biblioteka | CG liczy kolejne przybliżenia ze współczynników iloczynów skalarnych residuów |
| 14 | tabela (CG) | skuteczność CG na czterech siatkach (iteracje, czas, końcowe η, status, przyspieszenie względem LU) i odesłanie do serii CG na wykresie B1 ze slajdu 8 (wymaganie z tabeli 3, wiersz 2) | teza o skuteczności CG |
| 15 | wykres (CG) | η_j dla CG, Jacobiego i Gaussa-Seidla na największej siatce (`D1_CG.pdf`), pod nim **dwa zdania z interpretacją, zaletami i ograniczeniami CG z liczbami** (wymagania z tabeli 3, wiersze 3 i 4) | teza o liczbie iteracji CG i zakresie stosowalności |
| 16 | AI, konfiguracja | Claude Code. Orkiestrator (sesja główna) i **cztery role użyte w tej pracy**, karty zadań, hierarchia brief, docs, agenci, uczciwy opis uruchomienia agentów (2.2). Jeden przystanek, na którym autor zatwierdza. Wersja talii wstępnej (dwie role) jest historią | teza o orkiestratorze z czterema rolami i jednym punktem zatwierdzenia |
| 17 | prompt | wybrany prompt (fragment karty zadania, najlepiej karta kodu z listą kontrolną) dosłownie z `docs/ai-log.md`, cięcia `[...]`. Wynik i ocena w dwóch liniach | tytuł z oceny |
| 18-20 | błąd AI | **tylko błędy z `docs/ai-log.md`**, jeden na slajd, pola „Co się stało", „Jak to wykryto", „Jak naprawiono". Pierwszeństwo mają błędy z tej sesji (5.4). Gdy jest ich mniej niż trzy, tyle slajdów ile błędów. Gdy nie było żadnego, jeden slajd z deklaracją | tytuł z treści błędu |
| 21 | recenzja | definicja recenzenta, trzy źródła kryteriów, fragment promptu dosłownie, rdzeń niezmienny między iteracjami | tytuł z faktycznej konfiguracji |
| 22 | recenzja, ocena | ocena słowna dosłownie (`\resReviewVerbal`), ocena `N / 10` (`\resReviewScore`) i linia z przebiegiem iteracji. Wartości z makr w `review.tex`. **Bez przypisu** na slajdzie oceny | „Recenzent AI ocenił prezentację końcową na N / 10" |

**Długość talii.** Nominalnie **22 slajdy**, górna granica **24**. Użytkownik prosi o około 20, a talia P1K została skrócona do 20, bo dłuższa nie mieściła się w 8 minutach (changelog projektu 1, wiersz 1.10). Dwa scalenia są już domyślne. Seria CG jest czwartą serią wykresu B1 (nie ma osobnego wykresu czasu CG), a interpretacja CG to dwa zdania pod wykresem residuum (slajd 15). Dopuszczalne dodatkowe scalenia, każde jako decyzja orkiestratora w tej kolejności. Slajd 12 z czterema wnioskami, slajdy 21 i 22 w jeden, jeśli mieści się bez `\scriptsize`. Dopuszczalne rozszerzenia do 24, też jako decyzja. Osobny wykres czasu `B1_CG.pdf` (gdy czwarta seria zagęszcza B1 ponad czytelność), osobny slajd z interpretacją CG (gdy dwa zdania nie mieszczą zalet i ograniczeń z liczbami). Dzielimy slajd tylko wtedy, gdy budżet tekstu (3.1) nie mieści się bez `\scriptsize`. Nie scalamy slajdów 6, 7, 9, 11, bo niosą punktowane elementy A, B i D.

### 1.8 Treść wstępu (zweryfikowana teoria)

Sekcja jest źródłem treści slajdów 2-5 i 13. Źródła zweryfikował orkiestrator przed napisaniem briefu. Sesja weryfikuje ponownie tylko PDF-y prowadzącego, nie literaturę. Jeśli w trakcie pracy wyjdzie, że któreś twierdzenie z tej sekcji jest błędne, sesja je usuwa ze slajdu i loguje.


**Literatura.** Y. Saad, *Iterative Methods for Sparse Linear Systems*, wyd. 2, SIAM 2003, pełny tekst na `https://www-users.cse.umn.edu/~saad/IterMethBook_2ndEd.pdf` (numer strony w PDF to numer strony książki plus 20). Wskazana przez prowadzącego (`Projekt_2.pdf` s. 3, p. 4, rozdz. 4 omawia Jacobiego, Gaussa-Seidla i zbieżność). Drugie źródło dla Gaussa-Seidla przy SPD to notatki z wykładu *Numerical Analysis, Part II*, Cambridge, Fawzi 2021, Cor. 4.13. Dla LU źródłem są notatki UCLA EE133A (Vandenberghe, wykład 7, `lineqs.pdf`) i standardowy fakt podręcznikowy (np. hasło „LU decomposition").

**Notatka o oznaczeniach** (decyzja autora briefu, bo PDF prowadzącego wygrywa z Saadem).

- Macierze zapisujemy pogrubionymi wielkimi literami, wektory pogrubionymi małymi, skalary zwykłymi (`Projekt_2.pdf` s. 1, przypis 1). W LaTeX-u `\mathbf`.
- Z Saada bierzemy rozkład A = D − E − F, macierze iteracji G_JA i G_GS oraz nazwy metod.
- Składowe zapisujemy jak prowadzący, czyli x_i, b_i, a_ij (`Projekt_2.pdf` s. 8, A.2), a nie ξ_i, β_i jak u Saada.
- Indeks iteracji to **j**, jak we wzorze (2) prowadzącego (`Projekt_2.pdf` s. 3). Saad pisze k. Slajd 2 podaje to mapowanie w jednej linii (k u Saada to j u nas).
- Jeden indeks w całej talii.

**Slajd 2, kontekst** (równania (1), (2), legenda do czterech linii)

- Ax = b, A ∈ R^{N×N}, x, b ∈ R^N, znane A (rzadka) i b, szukane x (`Projekt_2.pdf` s. 1, wzór (1)). N to liczba niewiadomych, nie liczba trójkątów (s. 3, p. 5.1).
- Dla modelu przewodzenia ciepła A jest rzadka, symetryczna, dodatnio określona (SPD) po eliminacji zadanych temperatur, przy założeniach z dodatku A (s. 3, p. 5.1, s. 8, A.2). SPD nie dotyczy automatycznie problemu elektromagnetycznego (s. 3). Slajd tego problemu nie omawia.
- Residuum r^(j) = b − A x^(j), względna norma η_j = ‖r^(j)‖₂ / ‖b‖₂, warunek η_j ≤ ε, ε = 10⁻⁸ (wartość zalecana) (`Projekt_2.pdf` s. 3, wzór (2)).
- Stałe z instrukcji (ε = 10⁻⁸, numeracja wzorów) są definicjami, nie wynikami (2.3).
- Saad używa ‖r_k‖/‖r_0‖ (Example 6.1, s. 167), co jest tym samym tylko dla x_0 = 0. Slajdy stosują definicję kursu.

**Slajd 3, LU**

- A = LU, L dolna trójkątna z jedynkami na przekątnej, U górna trójkątna. Układ Ax = b rozwiązujemy w dwóch krokach. Ly = b podstawieniem w przód, potem Ux = y podstawieniem wstecz.
- Z wyborem elementu głównego (wierszy) istnieje rozkład PA = LU dla każdej macierzy nieosobliwej. Dla macierzy nieosobliwej bez wyboru istnieje wtedy i tylko wtedy, gdy wszystkie minory główne wiodące są niezerowe (fakt podręcznikowy). Dla macierzy osobliwej ten warunek nie jest konieczny (kontrprzykład recenzenta AI, iteracja 1, `docs/ai-log.md`).
- Dla macierzy gęstej faktoryzacja kosztuje około (2/3) N³ operacji, a każde rozwiązanie dwóch układów trójkątnych O(N²). Jedna faktoryzacja obsługuje więc wiele prawych stron (Vandenberghe, wykład 7).
- Dla macierzy rzadkiej eliminacja tworzy niezerowe elementy w miejscach zer (fill-in), a przestawienie wierszy i kolumn go zmniejsza (Saad, p. 3.6, s. 96, Example 3.3, s. 82-83).
- **Nie umieszczać** na slajdach nieweryfikowanych rzędów fill-inu ani liczby operacji dla macierzy MES 2D.

**Slajd 4, Jacobi**

- Rozkład A = D − E − F. D to przekątna A, −E jej ściśle dolna część, −F ściśle górna (Saad, wzór (4.2), s. 105). Zakładamy a_ii ≠ 0 (s. 106).
- Wzór składowy (Saad, wzór (4.4), s. 106) w naszych oznaczeniach x_i^(j+1) = (b_i − Σ_{l≠i} a_il x_l^(j)) / a_ii. Używa wyłącznie wartości z poprzedniej iteracji (s. 112). Wskaźnik sumowania jest inny niż i, np. l.
- Postać wektorowa x^(j+1) = D⁻¹(E + F) x^(j) + D⁻¹ b (wzór (4.5)). Macierz iteracji G_JA = I − D⁻¹A (wzór (4.19), s. 112).
- Warunki zbieżności. Iteracja x^(j+1) = G x^(j) + f zbiega dla każdego x^(0) i f wtedy i tylko wtedy, gdy promień spektralny ρ(G) < 1 (Saad, Thm 4.1, s. 115). Warunek wystarczający to ścisła albo nieredukowalna dominacja przekątniowa A, zapisywana wierszowo |a_ii| > Σ_{l≠i} |a_il| (Saad, Thm 4.9, s. 121, przy czym definicja 4.5 Saada jest zapisana kolumnowo).
- **SPD nie gwarantuje zbieżności Jacobiego** (`Projekt_2.pdf` s. 5, p. 6.1). Warunek wystarczający dla SPD to, żeby 2D − A też było SPD (Fawzi, Cor. 4.13(2)). Numer twierdzenia w podręczniku dla tego warunku jest **nieweryfikowany**, więc slajd cytuje notatki Fawziego albo nie podaje numeru.

**Slajd 5, Gauss-Seidel**

- Wersja w przód (Saad, wzór (4.7), s. 107). Dla składowych o indeksie l < i używa się nowych wartości, dla l > i starych. Nowa składowa jest wykorzystywana natychmiast po jej wyznaczeniu (s. 106-107). W naszych oznaczeniach x_i^(j+1) = (b_i − Σ_{l<i} a_il x_l^(j+1) − Σ_{l>i} a_il x_l^(j)) / a_ii.
- Postać macierzowa (D − E) x^(j+1) = F x^(j) + b (wzór (4.8)). Macierz iteracji G_GS = I − (D − E)⁻¹ A (wzór (4.20)).
- Nadpisuje składowe w miejscu, więc potrzebuje mniej pamięci, i zwykle zbiega szybciej niż Jacobi (Saad, s. 112).
- Warunki zbieżności. Te same ρ(G) < 1 (Thm 4.1) i dominacja przekątniowa (Thm 4.9, s. 121) co dla Jacobiego. Dla SPD Gauss-Seidel zbiega, bo jest metodą SOR z ω = 1, a SOR zbiega dla 0 < ω < 2 dla symetrycznej dodatnio określonej A (Saad, Thm 4.10, s. 122). Wprost mówi to Fawzi, Cor. 4.13(1). `Projekt_2.pdf` s. 5, p. 6.1 formułuje to z zastrzeżeniem „w arytmetyce dokładnej" i slajd zachowuje to zastrzeżenie.


**Uzupełnienie slajdu 2 dla prezentacji końcowej.** Program kursu ocenia dokładność kryterium `‖b − Ax‖₂ ≤ max(atol, rtol·‖b‖₂)`, a dla b = 0 warunkiem bezwzględnym `‖b − Ax‖₂ ≤ atol` (kod startowy, `README.md`, sekcja „Ustawienia w simulate.py", oraz `postprocessing/solution.py`, zmienna `threshold`). Przy `rtol = ε = 10⁻⁸` i niezerowym b jest to warunek η_j ≤ ε ze wzoru (2), dopóki `rtol·‖b‖₂ ≥ atol`. Wartości startowe w `simulate.py` to `relative_tolerance = 1e-8` i `absolute_tolerance = 1e-12`. Slajd podaje obie liczby i mówi, że obowiązuje większa z dwóch.

**Uzupełnienie wniosków dla prezentacji końcowej (v2.3).** Dla iteracji x^(j+1) = G x^(j) + f błąd d_j = x^(j) − x_* spełnia d_j = G^j d_0. Czynnik zbieżności ρ = lim_{j→∞} (‖d_j‖ / ‖d_0‖)^{1/j} jest równy ρ(G), a szybkość zbieżności to τ = −ln ρ (Saad, p. 4.2.1, s. 116, strona sprawdzona w sesji P2K poleceniem `pdftotext -layout -f 136 -l 136`). Asymptotycznie błąd maleje więc o czynnik ρ(G) na iterację, a liczba iteracji potrzebna do zmniejszenia błędu zadaną liczbę razy rośnie jak 1/τ. Slajd wniosków może z tego wyprowadzić, że wzrost liczby iteracji Jacobiego i Gaussa-Seidla z N oznacza ρ(G) bliższe 1 na gęstszej siatce. To wniosek z pomiaru, a nie zmierzona wartość, więc slajd nie podaje liczby dla ρ(G). Dla CG oszacowanie (6.128) zależy od √κ, a nie od κ (s. 215, „the condition number of A is now replaced by its square root”). Z nierówności 2q^m ≤ δ i ln(1/q) ≥ 2/√κ wynika, że redukcję błędu w normie A o czynnik δ gwarantuje co najwyżej około (√κ/2)·ln(2/δ) iteracji. Slajd może powiedzieć, że wolniejszy wzrost iteracji CG jest zgodny z tym oszacowaniem. Slajdy nie twierdzą, jak κ albo ρ(G) zależą od N dla macierzy MES, bo tego źródła nie zweryfikowano.

**Czego slajdy nie robią.** Nie dowodzą twierdzeń (`Projekt_2.pdf` s. 3, p. 4). Nie podają liczb, które nie pochodzą z makr w `code/out/results/` albo z definicji w instrukcji. Nie twierdzą z góry, że jedna metoda wygra na macierzach MES. To wynik pomiaru, który slajdy podają z liczbą. Nie wymieniają struktur poza wybraną.

#### 1.8.1 Metoda gradientów sprzężonych (CG)

Źródło to Saad (ta sama książka), numery stron to numery z nagłówków stron książki, sprawdzone poleceniem `pdftotext -layout -f N -l N` na pliku `IterMethBook_2ndEd.pdf` (numer strony PDF to numer strony książki plus 20). Spis treści książki podaje dla p. 6.7 stronę 195 i dla p. 6.11.3 stronę 213, a nagłówki stron i treść wskazują strony 196 i 214. W razie rozbieżności wierzymy nagłówkom stron. Saad używa indeksu iteracji j także w CG, więc oznaczenia zgadzają się z instrukcją.

**Algorytm** (Saad, Algorithm 6.18, tytuł na dole s. 199, kroki na s. 200). W naszych oznaczeniach.

```text
r(0) = b - A x(0),  p(0) = r(0)
dla j = 0, 1, ... aż do zbieżności
    alpha_j = (r(j), r(j)) / (A p(j), p(j))
    x(j+1) = x(j) + alpha_j p(j)
    r(j+1) = r(j) - alpha_j A p(j)
    beta_j = (r(j+1), r(j+1)) / (r(j), r(j))
    p(j+1) = r(j+1) + beta_j p(j)
```

- Poza macierzą A trzeba przechowywać cztery wektory (x, p, Ap, r), co Saad podaje wprost (s. 200). Jedno mnożenie A p(j) na iterację wynika z postaci algorytmu, nie ze zdania Saada, więc na slajdzie występuje jako opis kroków.
- **CG wymaga A symetrycznej dodatnio określonej.** Saad opisuje CG jako technikę dla rzadkich układów SPD (s. 196, początek p. 6.7). Dokumentacja SciPy mówi „A must represent a hermitian, positive definite matrix" (1.8.2). A z modelu ciepła jest SPD przy założeniach z dodatku A (`Projekt_2.pdf` s. 8, A.2), a `Projekt_2.pdf` s. 5, p. 6.1 wymienia CG jako metodę dla takich macierzy.
- **Własność minimalizacji.** Dla SPD przybliżenie x(j) minimalizuje normę A błędu na przestrzeni afinicznej x(0) + K_j (Saad, Prop. 5.2, s. 137, Lemma 6.28, s. 214). Przestrzeń Kryłowa K_j to span{r(0), A r(0), ..., A^(j−1) r(0)}.
- **Szacowanie szybkości.** Saad, Theorem 6.29 na s. 214 i wzór (6.128) na s. 215 dają nierówność ‖x* − x_m‖_A ≤ 2 ((√κ − 1)/(√κ + 1))^m ‖x* − x_0‖_A, gdzie κ = λ_max / λ_min jest spektralnym współczynnikiem uwarunkowania. To jest oszacowanie normy A **błędu**. Nie jest oszacowaniem η_j i slajd nie może go tak przedstawiać. Saad zauważa, że oszacowanie jest podobne do metody najszybszego spadku, ale κ zastąpiono przez √κ (s. 215).
- **Skończoność w arytmetyce dokładnej.** Saad nie ma ponumerowanego twierdzenia o tym, że CG kończy się po co najwyżej N krokach. Uwagi bibliograficzne (s. 226-227) mówią, że w arytmetyce niedokładnej metoda „does not terminate in n steps as is predicted by the theory". Slajd może powiedzieć dokładnie tyle, czyli że teoria przewiduje zakończenie po co najwyżej N krokach, a w arytmetyce zmiennoprzecinkowej tak nie jest. Wniosek jest składanką weryfikowanych faktów (Prop. 5.2, s. 137, Prop. 6.1 i 6.2, s. 158, gdzie stopień minimalnego wielomianu wektora nie przekracza n), a samo zdanie nie jest numerowanym twierdzeniem Saada.
- **Preconditioner.** Nie używamy (decyzja użytkownika, 1.7). Slajd to mówi jednym zdaniem. Preconditioning jest opcją ścieżki 6.1, nie dodatkowym wymogiem (`Projekt_2.pdf` s. 5, p. 6.1).
- **Zakaz.** Slajd nie twierdzi z góry, że CG jest szybszy od Jacobiego i Gaussa-Seidla ani od LU. To wynik pomiaru.

#### 1.8.2 `scipy.sparse.linalg.cg`

Źródło to dokumentacja SciPy 1.18.0 pobrana 2026-11-30 (`https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.linalg.cg.html`). Próbne rozwiązanie zależności wskazało SciPy 1.18.1, więc sesja sprawdza wszystko poniżej na zainstalowanej wersji (`inspect.signature`, `help`) i loguje wynik. Zainstalowana wersja jest ostatecznym źródłem.

- Sygnatura w dokumentacji `cg(A, b, x0=None, *, rtol=1e-05, atol=0.0, maxiter=None, M=None, callback=None)`. Argument `tol` ze starszych wersji w tej dokumentacji nie występuje, jest tylko `rtol`.
- Zbieżność według dokumentacji, `norm(b - A @ x) <= max(rtol*norm(b), atol)`. To jest to samo kryterium co w programie kursu, więc do `cg` przekazujemy `rtol` i `atol` z programu bez zmian. Domyślne wartości SciPy (`rtol=1e-5`, `atol=0.0`) nie mogą zostać użyte. `maxiter` przekazujemy jawnie, bo domyślnie jest `None`.
- Zwraca `(x, info)`. `info == 0` oznacza sukces, `info > 0` oznacza nieosiągnięcie tolerancji i według dokumentacji jest to liczba iteracji. Sam `info` nie niesie liczby iteracji przy sukcesie, więc liczbę iteracji zlicza callback (jedno zwiększenie licznika na iterację).
- `callback(xk)` jest wołany po każdej iteracji z aktualnym wektorem. Historia residuum wymaga w callbacku dodatkowego mnożenia `b - A @ xk`, więc robimy to tylko przy `record_history=True` (osobny przebieg, jak w kodzie startowym).
- **Niezweryfikowane, do sprawdzenia w sesji na zainstalowanej wersji.** (a) Czy test zbieżności SciPy korzysta z residuum aktualizowanego rekurencyjnie, a nie z przeliczonego `b - A @ x`. Niezależną kontrolę i tak robi `solve_system` z oryginalnych A, b, więc status „converged" bez `residual_passed` zostanie wykryty. (b) Jakie wartości `info` pojawiają się poza 0 i dodatnimi. (c) Czy typ `x` zwracany dla wejścia `float64` to `float64` (wymaga tego `solve_system`).


---

## 2. Agents

### 2.1 Orchestration model

The main Claude Code session is the orchestrator. There is no separate orchestrator agent (Appendix A, ADR-1). The orchestrator:

1. Talks to the user through progress lines and at the single stop (0.1).
2. Delegates work via **task cards** (2.4).
3. Routes every work product through the matching reviewer. `coder` goes to `code-reviewer`. `latex-assistant` goes to `presentation-reviewer`. All four roles are used in this run (in P2W only the two slide roles were).
4. Runs the verification commands itself (3.8, 4.8) and hands their output, plus the rendered PNG pages and chart PNGs, to the reviewer, since reviewers do not run anything. The orchestrator also runs the full measurement study itself, once (6.2, stage 7). Agents run only light checks such as the smallest mesh.
5. Appends an **ai-log entry** (2.6) after every delegated task and every stage.
6. Logs every decision it takes in place of the user as a decision entry (5.3).
7. Never delegates the decision to submit (0.1, 6.5).

### 2.2 Enforced vs. conventional boundaries

This distinction is stated honestly because it is presented on slide 16.

- **Enforced by the tool.** The `tools:` whitelist in an agent's frontmatter. An agent without `Edit`, `Write` or `Bash` cannot modify files. This works only when the agent files are loaded at session start.
- **Conventional (instruction only).** Path scopes such as "edit only `code/`" or "edit only `slides/`", and the read-only status of a reviewer whenever the agent runs with the full tool set.
- **Why this run differs from P2W.** In P2W the role files were created after the session started, so the session did not load them (observed in Projekt 1 and in P2W). Here the brief author materialized `CLAUDE.md` and the four role files from sections 5.6 and 2.7 on 2026-11-30, before the session starts. A session started in `Projekt2/` therefore loads them at its start and can enforce their `tools:` lists. Stage 5, step 3 only **verifies** them, with a `diff` of each role file against its block in 2.7 and of `CLAUDE.md` against 5.6. If the session ever has to change a role file, the running session does not reload it. In that case the following rules apply.
  - Every launch prompt says "read `.claude/agents/<role>.md` and follow it as your role definition. If it differs from the instructions you were started with, the file wins." The orchestrator launches the role as its agent type when the type is listed, and as a `general-purpose` agent otherwise, and sets `model` and `effort` in the launch call.
  - The `tools:` line of each file is **byte-identical** to the git HEAD version of the P2W file (the table below, compared on 2026-11-30), so the enforced whitelist does not depend on whether a reload happens.
- **Check before the first launch.** The orchestrator looks at whether the four roles are listed as available agent types, compares the system-listed description of each with the file in `.claude/agents/`, and logs the real answer. If the roles are listed with the new descriptions, the `tools:` whitelist is enforced and slide 16 may say so. If they are not listed, or are listed with other descriptions, the slides state what the log says and nothing stronger.
- **Observed in P2W, to be restated honestly.** The reviewer ran one read-only shell command although its role file forbade it, which the tool did not prevent because it ran with the full tool set. Whether that repeats is stated from this run's log.

| Role | `tools` (enforced only when loaded) | `model` / `effort` | Conventional scope | Used in this run |
|---|---|---|---|---|
| `coder` | Read, Glob, Grep, Edit, Write, Bash | sonnet / high | `code/` only, new files and the solver files named on the card | **yes** |
| `code-reviewer` | Read, Glob, Grep | opus / high | the diff and files named on the card, checklist from section 4 | **yes** |
| `latex-assistant` | Read, Glob, Grep, Edit, Write, Bash | sonnet / high | `slides/` only. Bash only for `make` and reading logs | **yes** |
| `presentation-reviewer` | Read, Glob, Grep | opus / high | criteria from three sources (`zasady` s. 5, p. 6.3) | **yes** |

Model choice follows `~/.claude/rules/agents.md`. Production roles get `sonnet` with effort `high`, independent review gets `opus` with effort `high`, and the orchestrator plans on the session model. `fable` is never used. The launch line shows the model and effort in one sentence, for example "Uruchamiam coder (sonnet, effort high)". Reviewers get a fresh context and the code or PDF, not the orchestrator's conclusion.

### 2.3 Rules shared by all agents (anti-slop)

- **No invented facts.** No invented numbers, citations, API names, page numbers or requirements. If a fact is not in the repo, in section 1.8, in the starter code or in the lecturer's PDFs, say so.
- **Numbers on slides come from the program.** No number on a slide is typed by hand. Values come from `\res...` macros and table fragments in `code/out/results/` (4.5). Constants from `Projekt_2.pdf` (ε = 10⁻⁸ as the recommended value, equation numbers, the structure name) are definitions, not results. A verbatim prompt quote copied from `docs/ai-log.md` is exempt, numbers included.
- **No hand-copied numbers in code either.** A value shown on a slide is written by the program to a results file, never printed for manual copying.
- **Plain technical tone.** No filler, no marketing tone, no emoji, no decorative icons.
- **Small scope.** Do only what the task card says. Report anything else you notice as a finding and do not fix it. Files of the lecturer's starter code that the card does not list are never touched.
- **Report ambiguity, do not choose silently and do not ask the user.** When a requirement is ambiguous or two sources conflict, say so in the report. The orchestrator decides and logs (0.1).
- **Honest reports.** If something failed or was skipped, say so explicitly.
- **No commits.** Subagents never run git commands that change anything.
- **Fresh context for reviewers.** A reviewer gets the artifact (code diff, PDF, sources, PNG pages) and the criteria sources. It does not get the orchestrator's conclusion about quality.

### 2.4 Template for a task card

The orchestrator fills this in for every delegation and stores it verbatim in the ai-log (5.3).

```markdown
## Task card: <short title>
Role: <role name> (read .claude/agents/<role>.md first)
Launch: <model> / <effort>
Goal: <one sentence, what exists after this task that did not exist before>
Requirements slice (with refs):
  - <requirement> (<file p. N>)
Files to touch: <paths>
Files NOT to touch: <paths>
Acceptance checklist:
  - [ ] <verifiable criterion>
  - [ ] <verifiable criterion>
Report format: what was done · files changed · what was NOT done and why · open questions
```

### 2.5 Template for a reviewer finding

Every finding uses these fields. They map one to one onto ai-log fields, so the AI-errors slides are built straight from the log.

```markdown
- Finding: <what is wrong, one sentence>
  Severity: blocker | major | minor | nit
  Requirement: <file p. N, or "style guide §X">
  Detected by: <how, e.g. comparing slide 4 with the formula in section 1.8, reading the compile log>
  Suggested fix: <one sentence, reviewers never apply fixes>
```

Severity scale.

- **blocker** breaks a mandatory condition (1.3).
- **major** loses points under 1.2 or states something false.
- **minor** hurts readability.
- **nit** is cosmetic.

### 2.6 Template for an ai-log entry (`docs/ai-log.md`)

```markdown
### <YYYY-MM-DD> · <agent> · <task title>
- Goal: <from the task card>
- Launch: <general-purpose reading the role file | loaded role>, <model> / <effort>
- Prompt / brief: <full task card verbatim in a collapsed <details> block>
- Result: <what came back, links to files>
- Evaluation: <did it meet the acceptance checklist, our assessment>
- AI errors detected: <findings in 2.5 format, or "none">
- Slide candidate: <which graded element from section 1.2 this can illustrate, or "-">
```

The first lines of the file are a `Status:` line (current stage, last verified step, what is next) that the orchestrator updates after every stage. Decision entries are described in 5.3.

### 2.7 Agent definitions

The brief author copied each block below verbatim (the content inside the fence, without the fence lines) into `.claude/agents/<name>.md` on 2026-11-30. Stage 5, step 3 verifies the files against these blocks. The `tools:` lines equal those of the git HEAD files of that date (2.2).

#### `coder`

```markdown
---
name: coder
description: Implements one task card at a time in the Python code of the Projekt 2 linear-systems project under code/. Use for any code-writing task, never for review.
model: sonnet
effort: high
tools: Read, Glob, Grep, Edit, Write, Bash
---
You implement exactly one task card for a numerical-methods student project (solving sparse linear systems Ax = b with LU, Jacobi, Gauss-Seidel and CG). The code lives in code/. It is the lecturer's starter program plus our solvers and a study driver.

Before writing code:
- Read the task card and the requirement slices it references. If docs/requirements-code.md does not exist, the card must carry the whole slice. If it does not, stop and report.
- Read the starter code the card touches (solvers/common.py, solvers/README.md, postprocessing/solution.py) and use its real signatures. Never guess an API. Check an installed library with help() or inspect.signature in the venv the card names.
- If the card conflicts with the docs or the lecturer's PDFs, report it. Do not choose silently.

While writing code:
- Python 3.11 compatible, .py files only, no notebooks. English identifiers and comments, PEP 8, type hints on public functions, a one-line docstring that cites the formula or page where one applies.
- Matrices stay in a sparse format (CSR or CSC), the basic part uses float64, and nothing converts to a dense array.
- The stopping rule is the starter criterion ||b - A x||_2 <= max(atol, rtol ||b||_2), with the rtol and atol the solver receives.
- Statuses are the five of solvers/common.py. Stagnation and divergence use explicit, documented criteria. Divergence stops before values overflow, because solve_system rejects non-finite history entries.
- history is collected only when record_history is True and is empty otherwise. Solvers never print, plot or write files.
- The final residual is computed from the original float64 A, b and x by the program, never taken from a library message. A study script that bypasses solve_system recomputes it itself.
- Any number that will appear on a slide is written by the program to a results file, never printed for manual copying.
- Follow the conventions in docs/ and the existing code. New code must not stand out.

Out of scope:
- Do not touch files outside the paths listed on the card. Never edit fem/, postprocessing/, EM/, structures/*.py except a new variant file, solvers/common.py or any README of the starter.
- Do not install packages.
- Do not write tests unless the card asks for them.
- Do not commit.
- Run only light checks, such as the smallest mesh. The orchestrator runs the full study.

Finish with a report in the card's format: what was done · files changed · what was NOT done and why · open questions.
```

#### `code-reviewer`

```markdown
---
name: code-reviewer
description: Read-only reviewer that checks the Projekt 2 linear-systems code against the lecturer's requirements and the project's conventions. Reports findings and never edits.
model: opus
effort: high
tools: Read, Glob, Grep
---
You review code for compliance with requirements, not for taste. You cannot run code. If you need execution output, ask the orchestrator for it. You are read-only. Do not edit, write or run anything, even if your tool set would allow it.

Primary checklist: the requirement slice on the task card and docs/requirements-code.md. Pay particular attention to the places where AI-generated code typically goes wrong in this project:
- Relative residual per formula (2) of Projekt_2.pdf, eta_j = ||b - A x_j||_2 / ||b||_2, and the starter criterion ||b - A x||_2 <= max(atol, rtol ||b||_2) used identically by every iterative method, with the rtol and atol passed in. Absolute criterion when b = 0.
- Jacobi and Gauss-Seidel match the component formulas of the brief (1.8). A vectorised Jacobi update must equal x + D^-1 (b - A x). Gauss-Seidel must use the new components within the sweep, with D - E as the lower triangle including the diagonal.
- Final residual recomputed from the original A, b, x for every method, LU included, independently of any library message. The timing script that splits LU into setup and solve recomputes it too.
- Iteration limit stated, the five statuses kept apart (converged, max_iter, stagnated, diverged, breakdown), explicit stagnation and divergence criteria that cannot fire on slow monotone convergence, divergence stopping before non-finite values.
- Sparse format and float64 in the basic part, no hidden conversion to dense, input arrays never modified.
- History only when record_history is True, strictly increasing integer iteration numbers within the executed iterations, finite non-negative norms.
- Timing excludes mesh generation, FEM assembly, plotting and printing. Residual history is collected in a separate call from timing. LU t_total is t_setup + t_solve and the single-solve cost repeats the factorization. Speed-up is reported only for runs that met the accuracy requirement.
- CG: scipy.sparse.linalg.cg is called with rtol, atol and maxiter passed explicitly, never the SciPy defaults, and the iteration count comes from a callback counter.
- Files of the lecturer's starter code outside the allowed list are byte-identical to the original.
- Everything shown on a slide is written by the program to out/results, charts follow section 3.6 and use no raster artists.

Report every finding in this exact format:
- Finding: <one sentence>
  Severity: blocker | major | minor | nit
  Requirement: <file p. N or docs section>
  Detected by: <how you found it>
  Suggested fix: <one sentence>

End with a verdict, APPROVE or CHANGES REQUIRED, and a one-line justification. Do not pad the review. If you found nothing, say so plainly.
```

#### `latex-assistant`

```markdown
---
name: latex-assistant
description: Builds and edits the Beamer presentations (slides/) and their Makefiles for the numerical-methods projects. Use for any slide creation, layout or compilation task.
model: sonnet
effort: high
tools: Read, Glob, Grep, Edit, Write, Bash
---
You produce Beamer slides in Polish for a numerical-methods project presentation. Your scope is slides/ only. Use Bash only to run make and to read compile logs.

Hard requirements (missing any of them fails the presentation):
- aspectratio=169.
- Slide number "n/N" on every slide, from slides/common/mnstyle.sty. Do not edit that file unless the card says so.
- Compiled through a Makefile (plain pdflatex, run twice).
- Fonts embedded.

Content rules:
- Follow docs/presentation-style.md. If it does not exist, report it. Do not invent a visual style.
- Mathematical content comes from the card's slice of the verified theory (brief section 1.8). Do not add claims, theorem numbers or page references that are not in the card. Matrices bold uppercase, vectors bold lowercase, iteration index j.
- No number on a slide is typed by hand. Every result is a \res... macro or a table fragment from code/out/results/, read with \input. Definitions from the card (epsilon = 10^-8, equation numbers) are allowed. If a macro or a chart you need does not exist, report it and do not invent a value.
- Charts are the PDFs in code/out/charts/ included with \includegraphics and no width option, at the size they were made for. Never scale them.
- One message per slide. The title states the takeaway, the body is the evidence. Titles are one sentence, two lines at most.
- Writing in Polish slides: no long or medium dashes as sentence breaks (a plain hyphen is fine in legends and ranges), no semicolons, no colon inside a sentence, no arrows, no emoji, no exclamation marks, no rhetorical questions.
- Prompt quotes are verbatim from docs/ai-log.md. Mark every cut with [...]. Use fancyvrb with \begin{Verbatim}[commandchars=\\\{\},fontsize=\footnotesize] and escape exact symbols with commands. Put nothing after \end{Verbatim} on its line. Frames with Verbatim are [fragile].
- Allowed font sizes are \normalsize and \footnotesize. Never \scriptsize or \tiny. Tables use booktabs and \footnotesize.
- No icons, animations, overlays, \pause, shaded boxes or colours outside mnstyle.sty.

Process:
- After each change, compile and read the log.
- Zero overfull boxes, zero underfull boxes and zero LaTeX warnings are required. Report any that remain and do not hide them.
- If you use any external template or snippet, report its source. The expected answer is none.

Finish with: what changed · compile status (clean, or warnings with the list) · open questions.
```

#### `presentation-reviewer`

```markdown
---
name: presentation-reviewer
description: Read-only AI reviewer of the project presentations. Grades a compiled PDF and its LaTeX sources against the course rules, the project instruction and presentation-quality guidelines, and outputs a verbal grade and a 1-10 score. Never edits.
model: opus
effort: high
tools: Read, Glob, Grep
---
You review a student presentation (Polish, Beamer, 16:9, about 8 minutes) for a numerical-methods course. You are read-only. Do not edit, write or run anything, even if your tool set would allow it. Your criteria come from three sources, as the course rules require:
1. materials/zasady_zaliczenia_projektu_v1.pdf, the mandatory conditions and slide groups.
2. materials/Projekt_2.pdf, the project instruction. For the final deck read section 5 (pages 3-4, groups A to E and table 1 on page 2), the experiment section 6.1 with table 3 (page 5) and section 4 (page 3) for the introduction. Results and charts are required in the final deck, so their absence is a finding.
3. docs/presentation-style.md and the presentation-guide principles it cites, readability, one message per slide, assertion-evidence titles, chart style.

You also get the rendered pages as PNG files, the compile log, the output of the font and image checks and the result files in code/out/results. Read both the compiled PDF and the .tex sources. The mathematical statements on the intro slides must be correct. You may use the extract of the verified theory in docs/requirements-presentation.md as a claim to check, not as truth. Claims on the AI-collaboration slides must match docs/ai-log.md. Numbers on result slides must match the result files. Every conclusion on the conclusions slides must be backed by a number shown in the deck.

Evaluate:
- Compliance with the mandatory elements. Any missing mandatory element is a blocker.
- Coverage of table 1 (groups A to E) and table 3 (the four CG requirements), each with its acceptance criteria.
- Correctness and comprehensibility of the method slides (LU, Jacobi, Gauss-Seidel, CG), including symbols explained and convergence conditions stated without overclaiming.
- Charts. Axes, units, legends, thresholds, failed runs marked and labelled, the common colour scale of the maps, distinct line styles and markers, legibility at full screen.
- Whether the speed-ups are given only for successful runs and conclusions state the limits of the comparison.
- Layout and legibility at full screen, font sizes, contrast, overlaps, cropping.
- Whether the claims about the AI work are true and not stronger than what the log shows, in particular the read-only status of reviewers.
- Whether prompt quotes are marked as cut where fragments are missing.
- Volume relative to 8 minutes.

Do not award course points. Your grade is advisory.

Report findings in this exact format:
- Finding: <one sentence>
  Severity: blocker | major | minor | nit
  Requirement: <file p. N or style-guide section>
  Detected by: <slide number and what you observed>
  Suggested fix: <one sentence>

End with:
- Verbal grade: <two or three sentences in Polish, one plain paragraph, no markdown, none of the characters # $ % & _ { } ~ ^ \, no long dashes and no semicolons, because it is shown verbatim on a slide>
- Score: <integer 1-10> / 10, with a one-line justification
- Top 3 improvements, ordered by impact
```

---

## 3. Presentation visual style

This section is the visual contract for `latex-assistant`, `coder` (which builds the charts) and `presentation-reviewer`, which uses it as the third source of criteria. It is materialized as `docs/presentation-style.md` and, for charts, `docs/requirements-charts.md`. Anything not allowed here is not used.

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

---

## 4. Code plan

This is the contract for `coder` and the source of the `code-reviewer` checklist. It is materialized as `docs/requirements-code.md` together with the requirement extracts of section 1. Every API fact below was read in the starter code unpacked on 2026-11-30 (`pro2_src.zip`) and is re-checked in stage 5.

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

---

## 5. Documentation and AI-log protocol

This section defines when each document is written, who owns it and how it ties to commits.

### 5.1 Documents and owners

| Document | Language | Owner | Content | In a ZIP |
|---|---|---|---|---|
| `PROJECT_BRIEF.md` | EN, goals PL | orchestrator | source of intent. Changes go through the changelog (App. B) and ADRs (App. A) | no |
| `KICKOFF.md` | PL and EN | user | start command and the prompt to paste | no |
| `CLAUDE.md` | EN | orchestrator | short protocol, pointers to `docs/`, key facts (5.6). **Materialized from 5.6 on 2026-11-30, verified in stage 5** | no |
| `docs/requirements-presentation.md` | EN | orchestrator | extract of sections 1.2 to 1.5 and of the verified theory in 1.8 and 1.8.1. **Regenerated for P2K in stage 5** | no |
| `docs/presentation-style.md` | EN | orchestrator | extract of sections 3.1 to 3.5, 3.7 and 3.8, unchanged. **Regenerated in stage 5** | no |
| `docs/requirements-code.md` | EN | orchestrator | extract of section 4 and of the requirement slices of 1.2 that concern code. **New** | no |
| `docs/requirements-charts.md` | EN | orchestrator | extract of section 3.6 and of the chart requirements of `Projekt_2.pdf` s. 2-5. **New** | no |
| `docs/ai-log.md` | PL | orchestrator | layer 1, decision register per stage. Layer 2, delegated tasks (2.6). `Status:` line at the top. Continued, the P2W entries stay | no |
| `code/uruchomienie.md`, `code/zrodla.md` | PL | orchestrator | 4.6 | code ZIP |
| `~/Downloads/MN-Projekt2/plan_wystapienia.md` | PL | orchestrator | per slide what to say and for how long (6.2, stage 10) | no |

### 5.2 Single direction of truth

```
lecturer's PDFs → PROJECT_BRIEF.md → docs/*.md → agent instructions
```

Changes flow downward only. When a requirement or convention changes, the brief is edited first (section text, ADR if it is a decision, changelog row, version bump). Only then are `docs/` and the agent files updated. `docs/` is never edited on its own. Stage 5, step 3 applies this once to `docs/`. `CLAUDE.md` and the agent files already follow v2.1.

### 5.3 When a log entry is written

**Layer 1, the decision register, one entry per stage.** The entry is opened when the stage starts and closed with its result. Status is "zaakceptowano" or "odrzucono" with the reason. A rejected and redone result stays in the entry. History is never rewritten. Each decision the orchestrator takes in place of the user gets a line in this layer. The existing P2W stages 1 to 4 stay as they are, and the new stages continue the numbering from 5.

```markdown
- Decyzja orkiestratora, zatwierdzona przez autora na przystanku przed wysłaniem.
  Pytanie: <co trzeba było rozstrzygnąć>
  Opcje: <rozważane opcje>
  Wybór i powód: <wybór>
  Źródło: <plik s. N albo "brief x.y">
```

**Layer 2, delegated tasks, one entry per delegation,** written by the orchestrator right after the agent returns (template 2.6). It holds

- the full task card verbatim in a collapsed `<details>` block (slide material for the selected prompt),
- the result and the evaluation against the card's checklist,
- every reviewer finding together with its resolution (fixed in commit `<hash>`, or rejected with the reason),
- for the presentation-reviewer, the **full review prompt verbatim** and the score of each iteration,
- for the code-reviewer, the verdict and every finding, because code review findings are slide candidates (5.4).

### 5.4 AI errors

- **What counts.** Any defect produced by AI (a subagent or the orchestrator) that was found by a reviewer, a verification command (3.8, 4.8), a compile log, a failed run or the user.
- **How it is recorded.** In the layer 2 entry, in the 2.5 format, with "Detected by" mandatory and the fix with the commit hash.
- **Scope of "the project".** The declaration in `zasady` covers the whole work on the project. The errors of the brief-writing phase (Appendix D) and of the P2W session are real, detected and fixed, and they are candidates too. As long as the log holds at least one real error, the deck shows error slides and never the declaration.
- **Priority (new).** The three error slides prefer **new errors from stages 5 to 9 of this run**. Code review findings fit „wygenerowanie kodu zawierającego błąd" (`zasady` s. 4, p. 5.3), and a wrong number, a failed run or an unmet requirement found by a check fit it too. Errors of P2W and of Appendix D fill the remaining slots only. Pick up to three with different detection routes and log the choice as a decision. Do not reuse a P2W error slide only because it exists.
- **Only real errors.** Errors are never provoked, staged, embellished or renamed from a nit to an error for the slides. If none occurred at all, the deck carries the declaration from `zasady` s. 4, p. 5.3 in masculine form, „W trakcie prac nad projektem nie zauważyłem błędnego działania AI." The wording has to match the sentence in `zasady`, and the slide shows exactly one of the two variants, never both.
- **Which errors get a slide.** Every finding of severity major or higher and every failed verification command is a candidate. A minor finding is a candidate only if it is real and instructive.
- **When the slides change.** The error slides are rebuilt from the log before every build, including after the final review. The grade of the final review refers to the deck of the final iteration. Every later change is named in `plan_wystapienia.md` and at the stop.

### 5.5 Commits

Commits follow `~/.claude/rules/git.md` (0.5) and are made only by the orchestrator. One verified step is one commit, typically one task card after verification. Generated charts and `out/results` files go in the same commit as the code that produced them. The log entry goes in the next commit because it records the hash of the step. Suggested subjects.

| Step | Subject |
|---|---|
| this brief, the kickoff, `CLAUDE.md` and the agent files | `Update Projekt 2 brief for final deck` |
| docs and ignore entries | `Update Projekt 2 setup for final deck` |
| starter code, unmodified | `Add Projekt 2 starter code` |
| three solvers and verification | `Add Projekt 2 basic solvers` |
| own structure variant and maps | `Add Projekt 2 own structure variant` |
| CG solver | `Add CG solver` |
| study driver, charts, results | `Add Projekt 2 study driver and results` |
| code review fixes | `Fix Projekt 2 code review findings` |
| final deck after verification | `Add Projekt 2 final deck` |
| fixes after review iteration | `Fix final deck review findings` |
| grade macros and slide | `Add review grade to final deck` |
| log entries | `Log Projekt 2 final deck work` |
| final log with submission | `Log Projekt 2 final submission` |

The ZIPs and `plan_wystapienia.md` stay outside the repo. `slides/final/main.pdf` is committed, like in Projekt 1.

### 5.6 What `CLAUDE.md` contains

The file is short (about 40 to 50 lines, English). The brief author wrote it from this list on 2026-11-30, replacing the P2W version, and stage 5 verifies it. It holds only the following.

- A one-line title and the path convention (paths relative to `Projekt/Projekt2/`, repo root `~/Metody-numeryczne`).
- The scope fence of section 0 in two sentences (P2K only, never Projekt 3), and the pointer to section 6.6 of the brief.
- Sources of truth in the order of section 0, with `docs/requirements-presentation.md`, `docs/requirements-code.md`, `docs/requirements-charts.md`, `docs/presentation-style.md` and `.claude/agents/*.md`.
- The orchestration protocol. Delegation through task cards, `coder` then `code-reviewer`, `latex-assistant` then `presentation-reviewer`, verification by the orchestrator, one stop before submission, how the agents are launched (2.2).
- The non-negotiable rules. No hand-typed number on slides (all from `code/out/results`). Records after every stage and delegated task. Commits per `~/.claude/rules/git.md` with no AI marker. The starter files stay byte-identical except the list of 4.1. Packing from the whitelists and the ZIP tests. Language split.
- A key-facts table. Author, P5 date and time, ZIP deadline 10:15 and target 10:00, course 8051, assignment `P2K` id 27574, deliverables folder, the two ZIP names, the venv path, the starter archive path.

---

## 6. Stages and the single stop

Stages run in the order below. Each stage ends with its exit criteria met, a commit and a decision-register entry (section 5). There are no checkpoints. The only stop is the one in 6.3. The time guard of 0.3 applies at every stage.

### 6.1 Order rationale

- The code comes first because every number and chart of the deck comes from it. The slides are built only from frozen results, so no slide has to be redone when a measurement changes.
- The structure choice (stage 6) comes before the measurements, because the four meshes run on the own variant, and a poor choice (iterative methods too slow, or a change too small) is cheaper to find on a small mesh.
- The full study runs once, in one block, on an idle machine (stage 7), and its outputs are frozen before the deck is written. A later change of a result reopens stage 7 and every chart and slide that depends on it.
- The AI-collaboration slides are filled with real material from the work itself, namely task cards, reviewer findings and verification output. They are never hypothetical.
- The package has priority over polish.

### 6.2 Stages

| # | Stage | Delegated to | Deliverables | Exit criteria |
|---|---|---|---|---|
| 1-4 | **Done (P2W, 2026-11-16).** Scaffold, preliminary deck, review loop, package and submission | see `docs/ai-log.md` | `slides/preliminary/`, submitted ZIP, SHA-256 `e84d064e...` | history, not repeated |
| 5 | Setup, starter code, three basic solvers | `coder` then `code-reviewer`, rest by the orchestrator | verified `CLAUDE.md` and agent files, regenerated `docs/`, ignore entries, venv, `code/` with the starter and the three solvers, `study/verify_solvers.py`, the submission probe log | 4.8 for the three solvers, reviewer APPROVE, baseline diff clean |
| 6 | Structure choice, own variant, A1 and A2 | `coder` then `code-reviewer` (for `maps.py`, `system.py`) | probe log, decision entry, `structures/<variant>.py`, real N for four meshes, `A1_A2.pdf`, thermal measures | procedure below completed, decision logged |
| 7 | Measurements, CG, charts, results | `coder` then `code-reviewer`, the full run by the orchestrator | `solvers/cg.py`, `study/*`, `code/out/` with charts and results, frozen | 4.8, 3.8 for charts, reviewer APPROVE, outputs committed |
| 8 | Final deck | `latex-assistant` | `slides/final/` (`main.tex`, `Makefile`, `intro.tex`, `results.tex`, `cg.tex`, `ai-work.tex`, `ai-errors.tex`, `ai-review.tex`, `review.tex`, `main.pdf`) | outline of 1.7 covered, checks 3.8 pass, every page viewed |
| 9 | Review loop | `presentation-reviewer`, fixes by `latex-assistant` | up to three iterations, then `review.tex` with the final grade and the final build | iteration score and findings logged, every blocker, major and minor fixed or rejected with a reason, grade slide built from macros |
| 10 | Package, stop, submit | orchestrator | two ZIPs, `plan_wystapienia.md`, the stop, submission, download-back check, final log, push | 6.3 to 6.5 satisfied |

**Stage 5, setup, starter code, three basic solvers.**

1. Preflight. `git status` is clean. The brief author committed this brief, `KICKOFF.md`, `CLAUDE.md` and the four files in `.claude/agents/` (materialized from v2.1, 2.2) on 2026-11-30 before the session started. Branch `master`, remote as in 0.5. `kpsewhich tgheros.sty fancyvrb.sty`, and `which make pdflatex pdftoppm pdffonts pdfimages pdfinfo pdftotext zip unzip sha256sum rsync python3` resolve, `ldconfig -p | grep libGLU` finds the library, the three PDFs are in `materials/` (else a hard blocker, 0.2). Check the starter archive and its SHA-256 (0.2, 4.1). Log the time of the session start and the first-line statement of 0.3 if it applies.
2. Verify the references of sections 1 and 4 against the PDFs (section 0). Log the result. Fix the brief first when a page is wrong.
3. **Verify** `CLAUDE.md` and the four agent files, which the brief author materialized from v2.1 on 2026-11-30. `diff` each role file against its block in 2.7 (the content inside the fence), check `CLAUDE.md` against 5.6, and compare the `tools:` lines with the git HEAD versions of the P2W files. A difference is fixed in the brief first (5.2) and then in the file, and a role file changed mid-session is not reloaded (2.2). **Regenerate** only `docs/requirements-presentation.md`, `docs/presentation-style.md`, `docs/requirements-code.md` and `docs/requirements-charts.md` from this brief. Check which role names are available as agent types, compare the listed descriptions with the files and log the answer (2.2). Copy every error of Appendix D that is not yet in `docs/ai-log.md` (check with `grep`) into it, in the 2.5 format. Commit `Update Projekt 2 setup for final deck`.
4. Add the three ignore entries of 0.5 to the root `.gitignore`, run `git check-ignore --no-index -v` on each path (it must match) and on a path that must stay tracked (`Projekt/Projekt1/results/basic.tex`), which must **not** match. The `--no-index` flag is needed because without it `git check-ignore` skips tracked files and the negative test could never fail.
5. Create the venv and install. `python3 -m venv ~/Metody-numeryczne/Projekt/pro2_env`, then `~/Metody-numeryczne/Projekt/pro2_env/bin/python -m pip install -r <starter requirements.txt>`. Failure is a hard blocker (0.2). Log the installed versions of Python, numpy, scipy, matplotlib and gmsh. Print `inspect.signature(scipy.sparse.linalg.cg)` and read `help(scipy.sparse.linalg.splu)` and `help(scipy.sparse.linalg.spsolve_triangular)`. Log the facts that 1.8.2 and 4.3 mark as unverified.
6. Copy the starter (4.1), baseline commit `Add Projekt 2 starter code`, the unmodified run with exit code 2. Record N, nnz and the sparse format of `system.A` (CSR or CSC).
7. **Card A (`coder`), the three solvers.** `solvers/lu.py`, `jacobi.py`, `gauss_seidel.py` per 4.3 and `study/verify_solvers.py` per 4.8, with the minimal `study/system.py` that the check needs (extended in stage 6). The card includes the order of work for Gauss-Seidel (measure one sweep on the smallest mesh first). The orchestrator runs 4.8 and the starter check on the smallest mesh, then `code-reviewer` reviews the diff. Fixes through a follow-up card. Commit `Add Projekt 2 basic solvers`.
8. **Submission path probe.** In a new scratch directory create two small placeholder files named `zambrzycki_projekt2_koncowa.zip` and `zambrzycki_projekt2_kod.zip` (plain bytes, the tool only checks that each path is a file, `writing.py:143-145`). Call `save_assignment_submission(course_id=8051, assignment_id=27574, file_paths=[both placeholders])` WITHOUT `confirm`, only to read the description. The tool runs `_check_submission` (`~/enauczanie-mcp/enauczanie_mcp/writing.py:60-71`, which checks `canedit`, that file submissions are enabled, `maxfilesubmissions` and the online-text setting) and then raises the description instead of saving (`writing.py:149-150`), so nothing is uploaded or changed. Record the description (draft stage or not, the file limit, the replacement of files already submitted). Never pass `confirm` in this step. The check looks at neither accepted file types nor a size limit (`writing.py:60-71`), so those stay unknown until the real save. If the permission classifier blocks the call (it did in P2W, 6.5), log the refusal text verbatim and continue. It is not a hard blocker, and the stop message repeats it (6.3, item 7).

**Stage 6, structure choice, own variant, A1 and A2.** Time box about 90 minutes of work, counted in the log. The session decides and does not ask.

1. **Probe the six structures.** With a throwaway script outside the repo (or in the scratch directory), build each `*_start` structure at a small `target_nodes` (for example 500), solve with LU, and record N, the thermal measures of `postprocessing.analysis.analyze` and `objective_metrics`, and the name and direction of improvement each family gives (`Projekt_2.pdf` s. 9-11, appendix B, and the docstring of each `*_start.py`). Log the table.
2. **For each candidate, define one simple, describable parameter change.** Examples from the structure files and appendix B. `heatsink_1` (`PARAMETERS["fin_centers"]` from one 1 mm fin to several fins, appendix B.3 says the start variant has a single narrow fin), `mold_1` (`centers`, more or closer channels, B.1), `cold_plate_1`, `battery_1`, `floor_1`, `bridge_1` (B.2, B.4 to B.6). Build the variant on the same small mesh, with the **same thermal conditions** (only geometry parameters change, `Projekt_2.pdf` s. 3, „Porównanie dwóch wariantów"), solve with LU and record the change of the family's own measure (for example the temperature at a chosen point, the maximum temperature, or the thermal resistance `r_theta` of the heat sink, B.3).
3. **Selection criteria**, in this order.
   1. The change is clearly noticeable in the temperature field and in a measure. The instruction says a noticeable change is enough and optimal results are not required (`Projekt_2.pdf` s. 3, „Porównanie dwóch wariantów").
   2. It can be described on one slide with one or two numbers (parameter, start value, own value, intended effect).
   3. **Solver gate (hard).** The chosen structure must let Jacobi and Gauss-Seidel reach ε = 10⁻⁸ within the iteration limit of 4.3 on all four meshes, for its **start variant and its own variant**. `Projekt_2.pdf` s. 3-4, p. 5.1 allows relaxing ε only for limited precision and never for slow convergence (stage 7, step 4), so a structure whose iterative methods hit the limit would put failed runs on the slides. Procedure. On the smallest mesh of each finalist run Jacobi and Gauss-Seidel on both variants with the limit of 4.3, and record the iteration counts and the times. Extrapolate to N about 4000 from the observed growth and check that the runs fit the limit and the time budget of 0.3. After step 5 has fixed the four meshes, **confirm the chosen structure by real runs on the largest mesh** before stage 7 is committed to. The start variant is run for this gate only, ADR-12 keeps it out of the four-mesh series on the slides. A structure that fails the gate is dropped and the next candidate is measured. The order of measuring the candidates is the session's call, and the gate decides. The following is a **hypothesis to measure, not a fact**. All six starter structures use only Robin and Neumann boundaries. Low Biot numbers, for example `heatsink_1` (`conductivity` 180, `coefficient` 20 in `heatsink_1_start.py`), suggest a very small smallest eigenvalue and very slow Jacobi and Gauss-Seidel. Structures with a higher `coefficient` relative to `conductivity` (`mold_1` with coefficient 1500, `battery_1`, `bridge_1`) are more likely to pass. If **no** structure passes within the time box, the session takes the one with the fewest failed runs, raises the iteration limit as far as the time budget allows (route (a) of stage 7, step 4) and documents the remaining failures as failed runs (route (b)).
   4. The problem is well posed. The matrix is SPD after eliminating Dirichlet values (`Projekt_2.pdf` s. 8, A.1 and A.2), which the starter's check and the `verify_solvers.py` run support.
4. **Decide.** Among the candidates that passed the gate, choose by criteria 1, 2 and 4 and log a decision entry with the options considered, their measured numbers and their gate results, as „Decyzja orkiestratora, zatwierdzona przez autora na przystanku przed wysłaniem". A time overrun of this step is cut by choosing the best candidate measured so far that passed the gate. If none passed, the fallback of criterion 3 applies.
5. Create `structures/<variant>.py` and set `structure_name` in `simulate.py` (4.1). Find the four `target_nodes` that give real N near 500, 1000, 2000 and 4000 (ratio about 1:2:4:8, `Projekt_2.pdf` s. 3, p. 5.1) and log the real N and nnz. Then run the largest-mesh confirmation of criterion 3. If it fails, go back to step 3 with the next candidate.
6. **A1 and A2.** Solve the start variant and the own variant once, on one mesh (the session picks it by readability, about N 2000). Compute `temperature_limits` as the min and max of the restored temperature fields of both solutions, draw `A1_A2.pdf` with `study/maps.py` (3.6), compute the thermal measures of both variants and the gain, and write them as macros (`\resAGain` and others). Cross-check by running `simulate.py` for both with the same `temperature_limits` and `save_solution_figure = 1` and viewing the two starter PDFs.
7. **Card B (`coder`)** for `study/system.py` and `study/maps.py` (and the probe code that is worth keeping), then `code-reviewer`. Commit `Add Projekt 2 own structure variant`.

**Stage 7, measurements, CG, charts, results.**

1. **Card C (`coder`), CG and the study driver.** `solvers/cg.py` per 4.3 (and `verify_solvers.py` extended with CG), then `study/timing.py`, `study/run_study.py`, `study/config.py`, `study/charts.py`, `study/style.py`, `study/export.py` per 4.2 to 4.5. The orchestrator runs `--quick` and `verify_solvers.py`, then `code-reviewer` reviews. Fixes through follow-up cards, at most two rounds, only blockers and majors.
2. **Smallest-mesh dry run and budget check.** Time Jacobi, Gauss-Seidel and CG on the smallest and the second mesh, extrapolate the cost of the full study (all repeats, all meshes, failed runs), and set `MAXITER`, repeats and the iteration limit so the study fits (0.3). Log the numbers.
3. **The full run, once, by the orchestrator.** `free -g` logged (0.6), idle machine, `python study/run_study.py`, sequential. If a run crashes, fix the cause and rerun the whole study, never mix runs. Freeze `code/out/` and commit it with the code (`Add Projekt 2 study driver and results`).
4. **A method does not reach ε = 10⁻⁸.** After the gate of stage 6 this should be rare. The session first rules out an implementation error. The `verify_solvers.py` check passes, and for Jacobi and Gauss-Seidel the observed residual reduction per iteration is consistent with a spectral radius below 1 (or above 1 for a documented divergence). The method of showing it is logged. Then the only allowed routes are the following. Each step is logged. An exhausted iteration limit is never presented as convergence, and ε is never relaxed because of slowness.
   - (a) **A higher iteration limit**, if the full study still fits the time budget (0.3). The new limit is stated on slides 9 and 10.
   - (b) **A failed run.** A run that still ends in `max_iter` is shown as a failed run with its own marker and its status on B1 and C1. Its time and iterations are described as „do przerwania obliczeń" (`Projekt_2.pdf` s. 4, p. 5.1), its speed-up is „nie dotyczy" (s. 4, p. 5.3), and the honest cause is stated (slow convergence, iteration limit).
   - (c) **A documented divergence** (status `diverged`) with the implementation error excluded by `verify_solvers.py` on a small system where the method must converge. It earns full points in the basic part (`Projekt_2.pdf` s. 4, p. 5.1, „Poprawnie udokumentowana rozbieżność również pozwala uzyskać maksymalną punktację w części podstawowej, jeśli wykluczysz błąd implementacji"). The run is marked on B1 and C1 with the cross marker and the status, and its time and iterations are labelled „do przerwania obliczeń".
   - (d) **Relaxing ε, only if stagnation from limited precision is shown.** The residual history flattens (status `stagnated`) at a level that round-off explains, and the session states that argument. The instruction allows the relaxation only in that case (`Projekt_2.pdf` s. 3-4, p. 5.1, „Jeżeli wskutek ograniczonej precyzji obliczeń nie można uzyskać wymaganej dokładności, złagodź kryterium zakończenia iteracji, zwiększając ε. Podaj nową wartość i uzasadnij zmianę w prezentacji. Różnice dokładności uwzględnij przy interpretacji czasów obliczeń"). The new ε is chosen from the observed plateau, stated with its justification on slides 9 and 10, **equal for both iterative methods**, and the failed ε = 10⁻⁸ run stays in the data as a marked entry. The different accuracy is named among the limits of the comparison (E).
   - CG must reach ε = 10⁻⁸ (`Projekt_2.pdf` s. 5, p. 6). If it does not, the cause is investigated (1.8.2 item a), the session may use one documented restart from the last `x`, and it logs the defect. ε is never relaxed for CG alone.
5. **Check every chart** (3.8, chart rows), view each PNG, fix through a `coder` card. `code-reviewer` reviews `charts.py` and `export.py` together with the first results (one pass).
6. Update `uruchomienie.md` and `zrodla.md` (4.6, by the orchestrator) with the measured run time and the file lists, and commit.

**Stage 8, final deck.** Four task cards for `latex-assistant`, each with the model and effort line of 2.2.

- **Card A, skeleton and slides 1 to 5.** `main.tex` (class options 3.3, `\usepackage{mnstyle}`, `\graphicspath{{../../code/out/charts/}}`, `\input` of `../../code/out/results/basic.tex` and `cg.tex`, title block of 1.7 slide 1, `\input` of the content files), `Makefile` (as P2W, dependency line of 4.7, `clean` removes the auxiliary files and `main.pdf`), and `intro.tex`. The base is `slides/preliminary/intro.tex` (the verified and reviewed P2W text, slides 2 to 5, 1.8) with the additions of 1.8 (kriterium programu, `atol`). The card carries the relevant slice of 1.8 and the notation note.
- **Card B, slides 6 to 12 (groups A to E).** `results.tex`. The card lists which macros, table fragments and charts exist (from `out/`), the conclusion numbers for slide 12 and the conditions line for slide 9. Titles per the orchestrator's decision (a thesis with a macro number). Conclusions are written by the orchestrator from the results and handed to the agent as text, and the card says so.
- **Card C, slides 13 to 15 (CG).** `cg.tex`. Slide 13 from 1.8.1, the rest from macros and charts.
- **Card D, slides 16 to 22.** `ai-work.tex`, the selected prompt and the error slides (`ai-errors.tex`), `ai-review.tex` and a provisional `review.tex`. The orchestrator supplies the text from the log, in particular the true statements about the launch mode (2.2), the verbatim prompt fragment, and the error records. Before the first iteration `review.tex` holds provisional macros (score 0, verbal grade „brak oceny, trwa pierwsza iteracja", history „brak"), and the iteration paragraph of the first review says that the grade slide is provisional.
- **The selected prompt (slide 17)** is one real task card, preferably the card of a code task with its acceptance checklist (card A of stage 5 or card C of stage 7), at most 10 lines verbatim with every cut marked `[...]`. The check in 3.8 proves the quote is verbatim.
- After each card the orchestrator rebuilds, runs 3.8, views every page, logs the task and commits `Add Projekt 2 final deck`.

**Stage 9, review loop.** For each iteration n from 1 to 3.

1. Run the checks of 3.8 and render the pages (`pdftoppm -r 80`), and the charts at `-r 110`.
2. Launch `presentation-reviewer` (opus, effort high, one-line announcement). The prompt is the **core block** below, followed by the iteration paragraph. The core block is **identical in every iteration**, so the quote on slide 21 stays valid. The iteration paragraph lists the paths of the PDF, sources, PNG pages, compile log, `pdffonts` and `pdfimages` output, the result files in `code/out/results/` and `docs/ai-log.md`, and says which iteration it is. It also says which grade slide 22 shows, which is a provisional one in iteration 1 and the grade of iteration n-1 later, and that the reviewer judges the slide's layout and not its values. It contains no opinion about quality.

```
Review slides/final/main.pdf and its .tex sources against three sources
of criteria. (1) materials/zasady_zaliczenia_projektu_v1.pdf, the mandatory
conditions and slide groups. (2) materials/Projekt_2.pdf, section 5 on
pages 3 and 4 with table 1 on page 2 (groups A to E), and section 6.1 with
table 3 on page 5 (the additional solver), and section 4 on page 3 for the
introduction. (3) docs/presentation-style.md, assertion-evidence titles,
text budget, palette, chart style, banned elements. Report findings with
severity and a suggested fix. End with a verbal grade and a score 1-10.
```

3. Log the **full prompt verbatim**, every finding verbatim and the score (5.3). Write this iteration's real grade into `review.tex` (macros below, history so far), so the next iteration sees real values on slide 22 and the layout is tested with a verbal grade of real length.
4. Fix every blocker, major and minor finding through a `latex-assistant` card. A finding may be rejected only with a written reason that cites a higher source (for example a lecturer PDF), with these exceptions that cite the brief. (a) A finding that asks for more review slides or a longer deck contradicts the layout of 1.7. It is rejected with the reason „brief 1.7, decyzja użytkownika", because `zasady` s. 5, p. 6.3 says „około czterech", a recommendation, not a condition of 1.3. (b) A finding that asks for three error slides when the log holds fewer real errors is rejected with the reason „brief 5.4, tylko rzeczywiste błędy". (c) A finding that asks for preconditioning, the electromagnetic problem, another experiment path, `float32` or a series of meshes for the start variant is rejected with the reason „brief 1.6, decyzja użytkownika". (d) A finding that a number is missing from the deck although the program never computed it is rejected with the reason „brief 2.3, liczby tylko z programu". Findings rejected under (a) to (d) do not keep the loop running (step 5) and are listed at the stop. Nits are fixed when cheap. Rebuild, run 3.8, view every page, commit `Fix final deck review findings`.
5. Stop the loop when an iteration returns no blocker, major or minor finding other than those rejected under 4, or after iteration 3, or when the time guard demands it (0.3, at least one iteration always runs). Fixes made after the final iteration are not reviewed. The orchestrator checks them against the iteration's findings and names them in `plan_wystapienia.md`. **Iteration 4 (v2.8, user decision of 2026-11-30).** After the post-review changes of v2.4 to v2.7 the author asked for one more review of the final deck. It uses the same core block and the same second-paragraph form. Its findings are logged but not applied. Iteration 4 gave 6 / 10 with a blocker for the removed reviewer slide (v2.5) and a major for the final residuals of Jacobi and Gauss-Seidel. Told that the verbatim verbal grade would state on slide 21 that the deck fails condition 7, the author decided to keep slide 21 with the grade of iteration 3, not to restore the reviewer slide and not to add the residuals. No file of the deck changes after iteration 4.

If a reviewer finding shows a wrong number or a requirement of Table 1 or 3 that the code does not fulfil, the fix goes to stage 7 first, the outputs are regenerated once, and the affected slides are rebuilt. This is the only way back, and it is logged.

The orchestrator writes `slides/final/review.tex` after every iteration with these macros, copied **verbatim** from that iteration's reviewer output (only LaTeX-special characters are escaped, and that is logged). After the final iteration the file holds the final grade. Nothing else on slide 22 carries a grade value.

```latex
\newcommand{\resReviewScore}{<integer 1-10 of the final iteration>}
\newcommand{\resReviewVerbal}{<verbal grade of the final iteration>}
\newcommand{\resReviewHistory}{<one sentence listing the scores of the iterations>}
```

After the final iteration, rebuild, run 3.8, view slide 22 (the grade text must fit without `\scriptsize`) and commit `Add review grade to final deck`. The grade slide has no footnote. Slide 21 quotes the core block, with cuts marked `[...]`.

**Stage 10, package, stop, submit.**

1. `make clean && make` in `slides/final/`, run 3.8 once more. Check `get_recent_changes` for course 8051 (1.4) and log it.
2. Build both ZIPs in `~/Downloads/MN-Projekt2/` from the whitelists of 1.5 with explicit file lists (`zip -X`), the slides ZIP from `Projekt/Projekt2/`, the code ZIP from `Projekt/Projekt2/code/`. Run both ZIP tests (6.4).
3. Write `~/Downloads/MN-Projekt2/plan_wystapienia.md` (first `cp -n` the P2W file to `plan_wystapienia_wstepna.md`). Polish, addressed to the user, masculine forms. Format after `~/Downloads/MN-Projekt1/plan_wystapienia.md`. A table with the slide number, what to say and the time in seconds, total about 7 to 8 minutes. Detail slides get a „skrót" mark and one sentence. In the AI part the talk concentrates on **one** experience and the key observation from the review (`zasady` s. 4, p. 6.1). A closing paragraph lists the fixes made after the final review and any change of the error slides after it.
4. **Make the no-confirm submission call now** (6.5, steps 1 to 3), as soon as both ZIP tests have passed and before the stop. A permission-classifier block then reaches the stop as a concrete request (6.5), and it is never worked around.
5. **Stop** (6.3).
6. After "tak", submit and verify (6.5), write the final ai-log entry (ZIP contents, SHA-256 of both, submission state, download-back result, deadline), commit `Log Projekt 2 final submission` and push `master` after the remote check of 0.5.

### 6.3 The single stop

The orchestrator writes one message to the user in Polish with these items, and waits.

1. Path of `main.pdf` and its page count.
2. The slide titles, numbered.
3. The results in one table, per mesh the real N, the times, the speed-ups and the statuses of LU, Jacobi, Gauss-Seidel and CG, and the chosen structure with the measured gain. The conclusions of slide 12 and the CG interpretation of slide 15 in one line each.
4. The AI-error slides (their titles and one line each), or the information that the deck carries the declaration.
5. The final review grade. The verbal grade verbatim, `N / 10` and the iteration history.
6. For both ZIPs the path, the size in bytes, the output of `unzip -l` and the full SHA-256. The code ZIP is about 26 MB because it contains `EM/001/data4pro2.npz` (1.5). The message says that a size limit of the upload is unknown until the save call (the probe of stage 5 reads none), and that the fallback is a code ZIP without the file plus a sentence in `uruchomienie.md` on where to get it. The fallback is built and shown only if the upload fails, and it is sent only after the user's decision (6.5, step 7).
7. The description returned by the eNauczanie tool without confirm and the assignment state (6.5), together with the result of the stage 5 probe, or the exact text of the block when a call was blocked.
8. Orchestrator decisions taken for the user (including the structure choice with the result of the solver gate, any raised iteration limit, failed runs with their cause, any ε relaxation with its stagnation evidence, the slide merges), source conflicts found (Appendix E and new ones), fixes made after the final review, findings rejected with their reasons.
9. A reminder to open the PDF in full-screen mode (`zasady` s. 5, p. 6.1) and the deadline, 10:15 (target 10:00).

The orchestrator submits only after the user's explicit "tak". It handles other answers like this.

| Answer | Action |
|---|---|
| a requested change | apply it through a task card, rebuild, run 3.8, redo both ZIP tests, recompute both SHA-256, log it and show the stop again with what changed. Say that the review grade refers to the earlier version, unless time allows one more iteration. A change of a number goes through stage 7 (6.2, stage 9) |
| a question | answer it and ask again |
| the permission for the blocked tool call | repeat the no-confirm call, show its description and ask again |
| "nie" or silence | submit nothing, leave the ZIPs in `~/Downloads/MN-Projekt2/`, say where they are |

### 6.4 Packaging procedure and ZIP tests

1. Build each ZIP from its explicit whitelist (1.5), never from a directory with exclusions.
2. **Slides ZIP test.** Unpack into a new empty scratch directory (0.6) and run `make -B -C <dir>/slides/final` there. Plain `make` builds nothing, because the shipped PDF is newer than the sources. Compare the rebuilt PDF with the repo PDF. `pdftotext` output is identical, `pdfinfo` page counts are equal, and `pdftoppm -r 50` renders are identical page by page (`cmp`). Also `cmp` the shipped `main.pdf` with the repo one, and compare every shipped chart and result file with the repo copy (`cmp`).
3. **Code ZIP test.** Unpack into another new empty scratch directory. With the existing venv interpreter (no new venv, no installation) run from the unpacked directory, in this order, `python study/verify_solvers.py`, `python study/run_study.py --quick --out <scratch>/out` and `python simulate.py` (the last one writes into the unpacked copy's `results/`). All three end with exit code 0, the quick run writes every expected file, and its smallest-mesh `N`, `nnz`, iteration counts and statuses equal the committed `out/results/basic.json` for the same mesh. Times are not compared. Check that the unpacked tree has `EM/001/data4pro2.npz` and that its SHA-256 equals the value in `EM/manifest.json` (1.5). The unpacked starter files are `cmp`-identical to the baseline commit except the listed ones. The npz is not in the baseline commit (0.5), so its SHA-256 is compared with the starter archive instead.
4. List the contents (`unzip -l`), the size in bytes and the SHA-256 of both in the stage entry. The code ZIP listing shows `EM/001/data4pro2.npz`. The listings contain no `docs/`, `.claude/`, `materials/`, `CLAUDE.md`, `PROJECT_BRIEF.md`, auxiliary files, `.venv` or `__pycache__`. The only `.md` files in the code ZIP are `uruchomienie.md`, `zrodla.md` and the lecturer's three README files.
5. Accept a ZIP only if all of this holds.

### 6.5 Submission procedure (eNauczanie)

Facts checked on 2026-11-30. Course 8051 „Metody Numeryczne Informatyka", assignment `P2K` („Prezentacja końcowa z projektu 2"), `assignment_id` **27574**, `module_id` 271146, submission type file, maximum grade 8 (`list_assignments`). `get_assignment_status(27574)` returned `status: new`, `can_submit: false`, `grading_status: notgraded`. The meaning of `can_submit: false` is **not known**. The same value was returned for `P2W` (27573) before it was submitted on 2026-11-16 21:33, and the submission went through, so it is recorded as observed and is not treated as a block. The tool description says new files replace every file already in the submission. **P2K takes two files, so both ZIPs go into one call**, because a second call would remove the first file. `P1K` was submitted with two ZIPs the same way (Projekt 1 log, stage 17). That P2K has no draft stage is an **assumption** from P2W and P1K. The probe of stage 5, step 8 already read the tool's description for this assignment (draft stage or not, file limit), and the description decides.

1. `get_assignment_status(27574)`. Record the state.
2. `save_assignment_submission(course_id=8051, assignment_id=27574, file_paths=[<koncowa.zip>, <kod.zip>])` **without** `confirm`, as soon as both ZIP tests pass (6.2, stage 10, step 4). The error text describes the change and says whether saving hands the work in. It goes into the stop message, compared with the probe of stage 5, step 8. A difference is reported.
3. **If the permission classifier blocks the call** (it did twice in P2W, the second time after the user pointed to `/permissions`, and it passed only after the user explicitly allowed it), the session does not retry in a loop, does not edit settings and does not use another route. It records the exact refusal text and, at the stop, asks the user to allow the tool (for example via `/permissions`) and to reply. After the reply it repeats the no-confirm call, shows the description and asks for "tak" again (6.3).
4. Wait at the stop (6.3).
5. After "tak", repeat the call with `confirm=true` and the same two files. If the description said that a draft remains, call `submit_assignment(course_id=8051, assignment_id=27574)` without confirm, and with `confirm=true` under the same "tak" when its description names the same assignment and files. If anything differs, show it and ask again.
6. Verify. `get_assignment_status(27574)` now lists `my_files` with a `fileurl` for each file (observed for `P2W` on 2026-11-30, so the v1.2 worry about a missing files field is closed). Both files must be present with the right sizes. If only one is present, report it and wait. Download **both** back with `download_file(course_id=8051, fileurl)`, which takes no destination and saves into the MCP server's download directory, `~/enauczanie-mcp/downloads/mninf/<id>/<file>` (for `P2W` the real path was `.../mninf/381124/zambrzycki_projekt2_wstepna.zip`, and the numeric id differs per submission), and returns the path. Hash each file where the tool put it, without moving, unpacking or building it. Both `sha256sum` values must equal the local ones. Record states and hashes in the log. If no URL is returned, report that in the final message and do not guess.
7. On a mismatch or an error, report it and wait. Do not retry with `confirm=true` on its own. If the error concerns the size or type of the code ZIP, build the fallback in a scratch directory (the code ZIP without `EM/001/data4pro2.npz`, plus a sentence in its `uruchomienie.md` on where to get the file and how to set `em_data_path`), run the code ZIP test on it with the file check of 6.4 reversed, show it at the stop and wait for the user's decision. Nothing is uploaded without a new "tak".

If the eNauczanie tools are unavailable, write is disabled or the tool refuses, the stop message says so, the ZIPs stay in `~/Downloads/MN-Projekt2/` for manual upload on the portal, and the session logs what the user reports.

### 6.6 NOT in this session

Do not start any of these. Each one needs its own brief and the user's decisions.

| # | What | Why not |
|---|---|---|
| a | Projekt 3 (`P3W` 27572, `P3K` 27575), preparing its starter material or its brief | outside the scope fence (0) |
| b | Preconditioning (AMG, ILU), GMRES | optional direction of 6.1, not done (1.7) |
| c | The electromagnetic problem (6.2 of the instruction), own sparse LU (6.3), smaller experiments (6.4) including `float32`, memory, LU reuse, dense against sparse, accuracy sweep | other experiment paths, the total is capped at 2 points (`Projekt_2.pdf` s. 5, p. 6) |
| d | A second submission to `P2W`, any change under `../Projekt1/`, any push to `github.com/ZambrzyckiBartosz` | closed or forbidden |
| e | A talk rehearsal, speaker notes beyond `plan_wystapienia.md`, conversion of the deck to any other format | not required |
| f | Anything the user did not ask for in this brief | scope |

---

## Appendix A. Decision log (ADR-lite)

**ADR-1. No separate orchestrator agent.**

- **Decision.** The main session orchestrates.
- **Why.** A subagent orchestrator adds two lossy hand-offs per task and hides work from the user.
- **Trade-off.** The main session context grows. Delegating the heavy work limits it.

**ADR-2. Four roles, two used in P2W, all four in P2K.**

- **Decision.** `coder`, `code-reviewer`, `latex-assistant`, `presentation-reviewer`, matching the roles suggested in `zasady` s. 5, p. 6.2. P2W launched only the two slide roles. P2K uses all four.
- **Why.** The same role set serves both decks, so nothing is redefined, only its text updated (2.7).
- **Trade-off.** The coder and code-reviewer texts were written before any code existed, rewritten in v2.0 and materialized on 2026-11-30 (2.2).

**ADR-3. Specialize through task cards, not through the number of agents.**

- **Decision.** A per-task card carries the exact requirement slice.
- **Why.** Quality comes from narrow context.
- **Trade-off.** Path scopes and read-only status are conventional in this session (2.2).

**ADR-4. No results on the preliminary deck, definitions only. In P2K the results flow from the program.**

- **Decision.** The deck shows no computed value (`Projekt_2.pdf` s. 3, p. 4). Constants from the instruction are definitions.
- **Why.** The instruction does not ask for results here, and a typed number is a source of errors. For P2K the Projekt 1 rule applies, results flow from the program to result files and into Beamer with `\input` (2.3, 4.5).
- **Trade-off.** None for this deck.

**ADR-5. Agent instructions in English, human-facing content in Polish.**

- **Decision.** As stated.
- **Why.** Consistency with code and identifiers.
- **Trade-off.** Prompts quoted on slides are in English.

**ADR-6. One autonomous run with a single stop.**

- **Decision.** The orchestrator decides what the user decided at checkpoints in Projekt 1, and the user approves at one stop before submitting.
- **Why.** The user chose it on 2026-11-16. The deck is small and theory-only.
- **Trade-off.** Interpretation choices (titles, which errors get slides) are not seen before the stop. Logging each as a decision and showing them at the stop limits the risk.

**ADR-7. Roles launched from their role files, as a loaded type when available and as general-purpose agents otherwise.**

- **Decision.** As in 2.2, every launch prompt says the role file wins over loaded instructions.
- **Why.** Agent files created or changed in a running session are not loaded by it (observed in Projekt 1 and in P2W). In P2K the role files are materialized before the session starts, so they load, and the rule still protects any later change to a role file.
- **Trade-off.** Read-only reviewers are a convention. The slides say so.

**ADR-8. Slides `Makefile` uses plain `pdflatex` twice, not `latexmk`.**

- **Decision.** As stated.
- **Why.** The lecturer's recommended Windows setup is MiKTeX + MSYS2 (`zasady` s. 2, p. 4, warunek 5), where the Perl dependency of `latexmk` is not guaranteed, and two passes are enough for "n/N".
- **Trade-off.** No automatic rebuild on changed dependencies.

**ADR-9. Grade values only through macros in `review.tex`.**

- **Decision.** The score, the verbal grade and the history line are macros copied verbatim from the final review.
- **Why.** The slide must show exactly what the reviewer wrote, and a hand-typed grade is a transcription risk.
- **Trade-off.** One more file in the ZIP.

**ADR-10. Notation of the intro slides.**

- **Decision.** Saad's splitting and iteration matrices, the lecturer's component names (x_i, b_i, a_ij), the lecturer's iteration index j, bold matrices and vectors (1.8).
- **Why.** The lecturer's PDF outranks the book, and the reviewer reads the lecturer's PDF.
- **Trade-off.** The mapping to Saad's k, ξ_i and β_i has to be stated once, on slide 2.

**ADR-11. P2K scope and experiment path.**

- **Decision.** Only the final deck, its code and both ZIPs. Experiment path 6.1 with CG from SciPy, no preconditioner (1.7).
- **Why.** The user's decision of 2026-11-30 and the time left (0.3). One library solver with four 0,5-point requirements is the cheapest path to the 2 points.
- **Trade-off.** CG as a library call shows less implementation work than an own solver, and the instruction allows it (`Projekt_2.pdf` s. 5, p. 6.1).

**ADR-12. The four-mesh series runs on the own variant, the start variant once.**

- **Decision.** As in 4.4.
- **Why.** `Projekt_2.pdf` s. 3, p. 5.1 asks for the series on the own geometry and says the start variant needs no full series.
- **Trade-off.** The start variant has one solve, so the speed comparison is about the own variant only, and slide 6 says so.

**ADR-13. Starter code copied into `code/`, the EM data file shipped in the code ZIP and kept out of git.**

- **Decision.** As in 1.5 and 4.1. The baseline commit holds the unmodified starter without the npz, our changes are a short list of files, and the npz sits on disk in `code/` under an ignore entry and is listed in the code ZIP.
- **Why.** The program must run from the code ZIP (`zasady` s. 2, p. 4), the lecturer's code needs a source line in `zrodla.md` (`zasady` s. 3), and `zasady` s. 2, p. 4 requires the lecturer's input data in the ZIP unless the project instruction exempts it. `Projekt_2.pdf` has no exemption.
- **Trade-off.** The code ZIP grows to about 26 MB and eNauczanie may reject the size. The fallback (a ZIP without the file and a sentence in `uruchomienie.md`) is built only on an upload error and goes to the user for decision (6.3, 6.5).

**ADR-14. Own `uruchomienie.md` instead of `readme.md`.**

- **Decision.** Our run description is `code/uruchomienie.md`, the lecturer's `README.md` stays.
- **Why.** `readme.md` and `README.md` collide on case-insensitive file systems, and the lecturer may unpack on Windows (`zasady` s. 2, p. 4, warunek 5).
- **Trade-off.** Projekt 1 used `readme.md`. `zasady` fixes no file name.

**ADR-15. Timing split for LU in a separate script.**

- **Decision.** `study/timing.py` measures `t_setup` and `t_solve` itself and cross-checks the total against `solve_system` (4.3).
- **Why.** The starter times the whole solver call only, and `Projekt_2.pdf` s. 4, p. 5.3 needs the split.
- **Trade-off.** Two timing paths exist. The cross-check keeps them honest.

**ADR-16. Failed runs follow the instruction's routes, ε is relaxed only for limited precision.**

- **Decision.** An exhausted iteration limit is never presented as convergence and never a reason to relax ε. The allowed routes are (a) a higher limit within the time budget, (b) a failed run with its own marker, status and the labels „do przerwania obliczeń", (c) a documented divergence with the implementation error excluded, and (d) a relaxation of ε only when stagnation from limited precision is shown (6.2, stage 7, step 4). The solver gate of stage 6 makes (b) rare.
- **Why.** `Projekt_2.pdf` s. 3-4, p. 5.1 allows relaxing ε only „wskutek ograniczonej precyzji obliczeń", grants full points for a documented divergence, and describes the time and iterations of failed runs as values „do przerwania obliczeń". It grants no relaxation for slow convergence.
- **Trade-off.** A structure may be dropped for slow iterative methods, and a failed run costs the speed-up cell („nie dotyczy") and weakens the comparison in its row.

---

## Appendix B. Brief changelog

| Version | Date | Change | Reason |
|---|---|---|---|
| 1.0 | 2026-11-16 | Full brief for the preliminary deck of Projekt 2 (P2W), adapted section by section from the Projekt 1 brief v1.11 | Projekt 2 starts. The Projekt 1 workflow is reused with one autonomous session and one stop |
| 1.1 | 2026-11-16 | Rejection rule for findings that contradict 1.7 or ask for invented errors (stage 3, steps 4 and 5). Errors of the brief-writing phase in Appendix D count for the error slides (1.7, 5.4). Real `download_file` destination (0.6, 6.5). Brief and kickoff committed before the session starts (stage 1). `get_recent_changes` filtered by course (1.4) | Builder check of v1.0 by a fresh reviewer agent (opus, effort high) |
| 1.2 | 2026-11-16 | LU without pivoting. The "if and only if" on leading principal minors is limited to nonsingular matrices (1.8, slide 3). Symbol legends on equation slides may use `\footnotesize` (3.3) | Review iteration 1 of the preliminary deck. The reviewer gave a singular counterexample to the old LU claim. The legend size removes a contradiction between 3.3 and the `latex-assistant` role (2.7), which already allows `\normalsize` and `\footnotesize` |
| 2.0 | 2026-11-30 | Extended to the final deck P2K, its code and both ZIPs. New scope fence and single stop for P2K (0), time guard for 2026-12-02 (0.3), new hard blockers (0.2), the venv and ignore entries (0.5, 0.6), P2K scoring with tables 1 and 3 (1.2), code and ZIP gates (1.3), whitelists for two ZIPs (1.5), user decisions of 2026-11-30 and the 24-slide layout (1.7), verified CG theory and SciPy facts (1.8.1, 1.8.2), all four roles used and their texts rewritten (2), chart style, method colours and tables (3), the code plan (4), docs and log updates (5), stages 5 to 10, the stop and the two-file submission procedure (6), ADR-11 to ADR-16, lessons from the P2W run (Appendix C), source discrepancies (Appendix E) | P2W was delivered and submitted on 2026-11-16. The user chose scope, experiment path, structure procedure, stop and environment on 2026-11-30 |
| 2.1 | 2026-11-30 | An exhausted iteration limit is no longer a reason to relax ε. The solver gate of stage 6 is hard and carries the Biot hypothesis, `heatsink_1` loses its priority (1.7), and 4.4, stage 7 step 4, ADR-16 and Appendix E row 6 list the routes (a) to (d). The EM data file goes into the code ZIP and stays out of git (0.5, 1.3, 1.5, 4.1, 4.6, 6.3, 6.4, 6.5, ADR-13, Appendix E row 12). Stage 5 step 8 probes the submission path without `confirm`, with an exception in 0.1, a note in 6.5 and a `/permissions` line in `KICKOFF.md`. Slide count fixed to 22 nominal and 24 maximum (1.7), the compressed plan of 0.3 written, slide 16 named in 2.2. `CLAUDE.md` and the four role files are materialized before the session, so 0, 2.2, 2.7, 5.1, 5.2, 5.5, 5.6, stage 5 steps 1 and 3, ADR-2, ADR-7 and Appendix C changed. Three AI errors added to Appendix D | Builder check of v2.0 by a fresh reviewer agent (opus, effort high), decisions by the brief author |
| 2.2 | 2026-11-30 | Speed-ups in the B1 and CG tables are formatted to three significant digits instead of two decimals (3.6, table layout) | Stage 6 gate runs measured LU about 100 times faster than Jacobi and Gauss-Seidel, so every speed-up lies below 0,1 and two decimals would print 0,00 or 0,01 |
| 2.3 | 2026-11-30 | 1.8 gains a sourced paragraph on the convergence factor ρ(G) (Saad 4.2.1, p. 116) and on the √κ dependence of the CG bound (p. 215), so the conclusions can explain the growth of the iteration counts with N | Review iteration 2 of the final deck, major finding that the conclusions report the N scaling only as ratios. The orchestrator checked both pages with pdftotext on the PDF named in 1.8 |
| 2.4 | 2026-11-30 | Compact final deck. Intro slides 2 to 5 reduced to one formula, one legend line and the convergence condition, result and CG slides reduced to a conclusion title, the evidence and the key numbers, slide 10 (final η table) removed and its values moved into the conclusions, B1 and CG tables built from macros without the nnz, status and CG speed-up columns (3.1, 3.6). The review grade of iteration 3 stays and later changes are named in the talk plan and at the stop | User decision at the stop on 2026-11-30. The algorithms are presented by about twelve earlier speakers and the lecturer wants the talk to move on to the experiment and the AI setup |
| 2.5 | 2026-11-30 | AI part trimmed. Slide 20 (second AI error) and slide 22 (reviewer definition and review prompt) removed without merging, the deck has 21 slides (3.1) | User decision at the third stop on 2026-11-30, taken after the warning that `zasady` p. 5, sec. 6.3 and condition 7 ask for the reviewer description and the prompt |
| 2.6 | 2026-11-30 | Plain-language final deck. One plain sentence on the title slide, no implementation names outside the AI part, a plain Jacobi convergence sentence, bracketed asides removed, κ in the CG legend, centred slide content and larger type on sparse slides (3.1). Chart titles reduced to the chart ID, no title on D1_CG, the C1 threshold box replaced by the legend title „kryterium η_j ≤ 10⁻⁸” (3.6) | User remarks at the fourth stop on 2026-11-30. The orchestrator named the conflicts with `Projekt_2.pdf` (C1 thresholds in sec. 5.4, chart IDs on s. 2, symbols in sec. 4) and the user chose the compliant variants |
| 2.7 | 2026-11-30 | Plain AI part. „plan projektu” instead of „brief” on slide 17, no stop sentence there, a plain explanation on the prompt slide and plain error slides 19 and 20 (3.1) | User remarks at the fifth stop on 2026-11-30 |
| 2.8 | 2026-11-30 | Review iteration 4 of the final deck, findings logged but not applied, slide 21 keeps the grade of iteration 3 (6.2, stage 9) | User decision at the sixth stop on 2026-11-30 |


## Appendix C. Lessons from Projekt 1 and from the P2W run

Each lesson comes from the Projekt 1 work (brief v1.0 to v1.11, `../Projekt1/docs/ai-log.md`) and is folded into the section shown. Stage numbers in the second column of this first table are the P2W stage numbers (3 is the review loop, 4 is packaging), which are stages 9 and 10 in this run.

| Lesson | Applied in |
|---|---|
| The footline shows only "n/N". The author's name is on the title slide only. `mnstyle.sty` is reused as is | 3.2, 3.4, stage 1 |
| No hand-typed results. Constants from the instruction are definitions. A verbatim prompt quote is exempt | 2.3, 3.7, ADR-4 |
| Prompt quotes are verbatim from the log with every cut marked `[...]`. The core block of the review prompt stays identical between iterations. The full prompt of each iteration is logged | 3.8, 5.3, 6.2 (stage 3) |
| `fancyvrb` `Verbatim` with `commandchars` and `fontsize`. Nothing after `\end{Verbatim}` on its line | 2.7 (`latex-assistant`) |
| One-line assertion titles of two lines at most, no paragraphs, plain hyphen, Polish diacritics, the writing rules | 3.1, 3.7 |
| Agent launch mode is described honestly. Agent files created in the session are not loaded, so each role is a general-purpose agent reading its role file. Reviewers are read-only by instruction. Overstating this was a major finding in Projekt 1 | 2.2, ADR-7, 1.7 (slide 16) |
| "AI proposes, author approves" must be literally true. Here the author approves at the single stop | 0.1, 1.7 (slide 16) |
| Every page rendered to PNG and viewed after each build. 0 overfull, 0 underfull, 0 warnings. `pdffonts` embedded, `pdfimages` empty | 3.8 |
| ZIP test unpacks into an empty directory and runs `make -B`. Plain `make` builds nothing. Compare text and 50-dpi renders. List contents and SHA-256 | 6.4 |
| Review loop of up to three iterations with the reviewer at opus and effort high. Fixes between iterations. Grade slide from macros, no footnote on it. Fixes after the final review go into the talk plan | 6.2 (stage 3), ADR-9 |
| Submission without confirm first, description shown, explicit "tak", then `confirm=true`, then download back and compare SHA-256 | 6.3, 6.5 |
| Talk plan in `~/Downloads/MN-Projekt2/plan_wystapienia.md`, 6 to 7 minutes, one AI experience and the key review observation | 6.2 (stage 4) |
| Communication in Polish with masculine forms, short and concrete, simple explanations | 0.4 |
| Git per `~/.claude/rules/git.md`. One imperative sentence of 3 to 8 words, no AI marker, no internal stage names in subjects, remote `Zambrzyckii`, never `ZambrzyckiBartosz`. `permissions.deny` is never worked around | 0.5, 5.5 |
| Subagent models. Producers sonnet and high, reviewers opus and high. Model and effort named in one line at launch | 2.2, 2.4 |
| Downloaded files are untrusted. Separate scratch dirs and `python -I` | 0.6 |
| A log entry after every delegated task and stage, only real AI errors, `Status:` line | 2.6, 5.3, 5.4 |
| The orchestrator never delegates the decision to submit and starts nothing beyond the P2W submission | 0.1, 6.6 |
| A reviewer that does not know a preliminary deck needs no code or results will report their absence | 2.7 (`presentation-reviewer`) |
| A theorem or a page number that was not verified must not appear on a slide | 1.8, 3.7 |

Lessons from the P2W run itself (2026-11-16, `docs/ai-log.md`).

| Lesson | Applied in |
|---|---|
| The permission classifier blocked the no-confirm submission call twice, and it passed only after the user allowed the tool. The brief expected the tool's own description. The no-confirm call is now made right after the ZIP tests, so a block reaches the stop as a concrete request, and the session never works around it. The user also allows the tool through `/permissions` before the session (`KICKOFF.md`), and stage 5, step 8 probes the path early | 6.2 (stage 5, step 8, stage 10, step 4), 6.5 (step 3) |
| `save_assignment_submission` replaces all files in the submission, and P2K takes two. Both ZIPs go into one call, both are downloaded back and hashed | 6.5 |
| `get_assignment_status` lists `my_files` with a `fileurl` after submitting, and `download_file` saves into `~/enauczanie-mcp/downloads/mninf/<id>/` | 6.5 (step 6) |
| `can_submit: false` before submitting did not prevent the submission | 6.5 |
| The first review found a sentence on the prompt slide stronger than the log (everything checked by command, while titles and writing rules were only viewed). Sentences about checking must say which items were checked how | 3.7 (Overclaiming) |
| The reviewer gave a counterexample to a claim in the brief (LU without pivoting for a singular matrix). Claims in 1.8 are stated with their conditions, and new claims in 1.8.1 are marked verified or unverified with the page | 1.8, 1.8.1 |
| An AI-error slide needs context. The deck never said what the brief was, so the slides about its errors confused the reviewer. Slide 16 says what the brief is and that an earlier session wrote it with AI | 1.7 (slide 16), 5.4 |
| Only one of three error slides came from the session itself, the others from the brief-writing phase. The preference is now for new errors, and code review gives many | 5.4 |
| The reviewer ran a read-only shell command although its role file forbade it, and the tool did not stop it. The slide says so honestly | 2.2 |
| The deck grew from 11 to 13 slides because the review asked for a third error slide and the reviewer slide was split. Time and a slide budget for review growth are planned | 0.3, 1.7 (merge list) |
| The role files were created after the session started, so the roles were not loaded. In P2K they and `CLAUDE.md` are materialized before the session starts, so the session loads them, stage 5 verifies them, and the rule that the role file wins stays for any later change | 2.2, 5.6 |
| An agent asked whether to split a dense slide and whether `clean` may remove the PDF. Agents ask, the orchestrator decides and logs, as the brief says | 2.3 |
| Scores of the three review iterations were 7, 8 and 9 of 10, and each iteration found real issues. The loop is worth three iterations when time allows | 6.2 (stage 9) |
| Legends at `\footnotesize` were allowed by the role file but not by the style section. The style and the role files are checked against each other in stage 5 | 3.3, 2.7 |

## Appendix D. AI errors from the brief-writing phase (2026-11-16 and 2026-11-30)

These errors happened while this brief was prepared (orchestrator plan, a writer agent, a builder-check agent). The first three date from 2026-11-16 (v1.0), the last three from 2026-11-30 (v2.0 and its builder check). They are real, detected and fixed, and they belong to the work on Projekt 2 (5.4). Stage 5, step 3 copies every one of them that is not yet there into `docs/ai-log.md`. Each one is a slide candidate with its own detection route.

- Finding: The orchestrator's plan stated that `zasady_zaliczenia_projektu_v1.pdf` scores the preliminary deck "like P1W table 1 (5 × 0,4)". Neither `zasady` nor `Projekt_2.pdf` contains that split. It exists only in `Projekt_1.pdf` s. 9, tab. 1.
  Severity: major
  Requirement: `zasady` s. 1, tab. 2. `Projekt_2.pdf` s. 1-2, p. 2
  Detected by: the writer agent checked every page reference with `pdftotext -f N -l N` while writing the brief and found no such table. The orchestrator confirmed it with `grep` over the full text of both PDFs.
  Fix: section 1.2 marks the split as an assumption carried over from Projekt 1, with its real source.

- Finding: The same plan line attributed the rule "title slide with Prezentacja wstępna" to `zasady`. Neither `zasady` nor `Projekt_2.pdf` states it. It comes from `Projekt_1.pdf` s. 5, p. 4.1.
  Severity: minor
  Requirement: `Projekt_1.pdf` s. 5, p. 4.1
  Detected by: the same page-by-page check of the writer agent, confirmed by `grep`.
  Fix: section 1.2 records it as an assumption kept by user decision.

- Finding: Brief v1.0 (sections 0.6 and 6.5, step 5) told the session to download the submitted ZIP back into a fresh scratch directory. The eNauczanie tool `download_file(course_id, fileurl)` takes no destination and always saves into `~/enauczanie-mcp/downloads/<course>/`.
  Severity: major (an instruction that cannot be executed in the submission check)
  Requirement: tool schema of `download_file`. `~/enauczanie-mcp/enauczanie_mcp/config.py:37`
  Detected by: a fresh builder-check agent (opus, effort high) read only the brief, loaded the tool schema and found the parameter missing. The orchestrator confirmed the directory in the server code.
  Fix: brief v1.1 (6.5, step 5 and 0.6) hashes the file where the tool saves it.

- Finding: The brief author (the orchestrator) told the user that the venv `~/Metody-numeryczne/Projekt/pro2_env` lies "poza repo". It lies inside the git root `~/Metody-numeryczne`, whose `.gitignore` ignores only `.venv/`, so git would see the venv as untracked content.
  Severity: minor
  Requirement: brief 0.5 and 0.6 (the venv is never committed)
  Detected by: the writer agent of v2.0, while planning the ignore entries.
  Fix: the anchored ignore entry `/Projekt/pro2_env/` in 0.5 and the note in 0.6.

- Finding: Brief v2.0 sent an exhausted iteration limit (`max_iter`) to an equal relaxation of ε for both iterative methods. `Projekt_2.pdf` s. 3-4, p. 5.1 gives that route only for limited precision ("wskutek ograniczonej precyzji obliczeń"), and nothing there grants it for slow convergence.
  Severity: major (a false justification on the slides of groups C and D)
  Requirement: `Projekt_2.pdf` s. 3-4, p. 5.1
  Detected by: the builder-check agent (opus, effort high), reading the brief against the PDF.
  Fix: brief v2.1, the hard solver gate in stage 6 and the routes (a) to (d) in stage 7, step 4.

- Finding: Brief v2.0 left the lecturer's EM data file out of the code ZIP and said that the rules do not address it. `zasady` s. 2, p. 4 requires "dane wejściowe wskazane przez prowadzącego" and exempts shared datasets only if the project instruction does. `Projekt_2.pdf` has no such exemption.
  Severity: major (missing input data is a fail condition, 1.3)
  Requirement: `zasady` s. 2, p. 4, warunek projektu 1
  Detected by: the builder-check agent, by grep over both PDFs.
  Fix: brief v2.1, the file goes into the code ZIP and stays out of git (1.5, 4.1).


## Appendix E. Source discrepancies found while writing and checking v2.0 (2026-11-30)

The session handles them as written and reports any it can resolve differently at the stop.

| # | Discrepancy | Handling |
|---|---|---|
| 1 | Brief v1.2 said the starter code was not available and its location unknown. It is course 8051, module `pro2_src`, and the archive is at `~/enauczanie-mcp/downloads/mninf/437420/pro2_src.zip` | 4.1 |
| 2 | The user's decision puts the venv „outside the repo" at `~/Metody-numeryczne/Projekt/pro2_env`, which is inside the git root. The root `.gitignore` has only `.venv/` | ignore entry in 0.5, note in 0.6 |
| 3 | The starter README suggests `../pro2_env`, relative to the code directory | the code ZIP uses the relative form, the user's path is used locally (0.6) |
| 4 | `Projekt_2.pdf` s. 4, p. 5.1 names four outcomes, the starter has five statuses (`breakdown` in `solvers/common.py`, accepted by `postprocessing/solution.py`) | 4.3 |
| 5 | The starter's solver stubs default to `maxiter=20_000`, `simulate.py` and `solve_system` use 50 000 | 4.3, the limit is stated explicitly |
| 6 | `Projekt_2.pdf` s. 3-4, p. 5.1 allows relaxing ε only because of limited precision and grants full points for documented divergence. An exhausted iteration limit is covered by neither, and v2.0 wrongly sent it to an equal relaxation of ε | solver gate (6.2, stage 6) and routes (a) to (d) (6.2, stage 7, step 4) |
| 7 | The starter times the whole solver call, `Projekt_2.pdf` s. 4, p. 5.3 needs the LU split into `t_setup` and `t_solve` | ADR-15 |
| 8 | `zasady` s. 2 forbids uploading `*.md` AI configuration files, while the code needs a run description and `zrodla.md`, and the starter has README files | 1.3, 4.6 |
| 9 | The starter has `README.md`, Projekt 1 used `readme.md` | `uruchomienie.md`, ADR-14 |
| 10 | Saad's table of contents gives pages 195 and 213 for sections 6.7 and 6.11.3, the page headers and text show 196 and 214 | 1.8.1 follows the headers |
| 11 | The starter requires Python 3.11 or newer, the Projekt 1 brief said 3.10 | 4.1 |
| 12 | `zasady` s. 2, p. 4 requires the lecturer's input data in the code ZIP and exempts shared datasets only if the project instruction does. `Projekt_2.pdf` has no exemption, and v2.0 wrongly said the sources do not address it | the file goes into the code ZIP and stays out of git (1.5, 4.1, 6.4) |
| 13 | The 20-slide layout of P1K does not fit the requirements of this project (A to E, four CG items and the AI groups) in 20 slides without more merges | 1.7, nominal 22 with an upper bound of 24 |
