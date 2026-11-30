# Projekt 2, start sesji (prezentacja końcowa P2K)

Uruchom Claude Code poleceniem z pierwszej ramki i wklej prompt z drugiej.

```
cd ~/Metody-numeryczne/Projekt/Projekt2 && claude
```

Sesja zrobi sama etapy 5 do 10 z briefu v2.1 (kod i solvery, wybór struktury, pomiary i wykresy, CG, prezentacja końcowa, recenzje, dwa ZIP-y) i zatrzyma się dokładnie raz, tuż przed wysłaniem do eNauczania. Wyśle oba pliki do zadania P2K dopiero po Twoim wyraźnym „tak". ZIP-y muszą być wysłane do środy 2.12, 10:15 (cel wewnętrzny 10:00).

`CLAUDE.md` i cztery pliki ról w `.claude/agents/` zostały zmaterializowane z briefu v2.1 (2026-11-30), więc nowa sesja ładuje je przy starcie. Nie zmieniaj ich przed startem.

Przed wklejeniem promptu wpisz w nowej sesji `/permissions` i zezwól na `mcp__enauczanie__save_assignment_submission` (oraz `mcp__enauczanie__submit_assignment`), bo w P2W klasyfikator uprawnień zablokował to wywołanie. Zezwolenie obejmuje też wywołanie z `confirm`, więc Twoje „tak" pilnuje brief, a nie klasyfikator.

```
Read section 0 of PROJECT_BRIEF.md (version 2.1) in this directory and follow it.
CLAUDE.md and the four role files in .claude/agents/ were written from it on 2026-11-30 and are loaded
at session start. Verify them in stage 5 and do not regenerate them, but regenerate docs/ before you delegate.
The scope is only the final deck of Projekt 2 (P2K), its code and its two ZIPs, nothing else.
Run stages 5 to 10 of section 6 without stopping, then stop exactly once, before you submit
anything to eNauczanie, and wait for my explicit "tak".
Never start Projekt 3 or anything outside the brief, and stop earlier only for a hard blocker of 0.2.
Talk to me in Polish and keep it short.
```

## Historia

Prompt z prezentacji wstępnej P2W (etapy 1 do 4, wykonane i wysłane 2026-11-16).

```
Read section 0 of PROJECT_BRIEF.md in this directory and follow it.
The scope is only the preliminary deck of Projekt 2 (P2W) and its submission, nothing else.
Run stages 1 to 4 of section 6 without stopping, then stop exactly once, before you submit
anything to eNauczanie, and wait for my explicit "tak".
Never start code, the FEM program, a structure choice, an experiment or the final deck.
Talk to me in Polish and keep it short.
```
