# Projekt 2, linear systems (Metody Numeryczne)

Paths are relative to this directory (`Projekt/Projekt2/`). The repository root is `~/Metody-numeryczne`.

## Scope

The only products are the final presentation of Projekt 2 (P2K), its code and the submission of both ZIPs to `P2K`. Projekt 3 in any form, `../Projekt1/` changes and a second submission to `P2W` are out of scope. Details are in brief sections 0 and 6.6.

## Sources of truth

A higher source wins and every discrepancy is reported to the user.

1. `materials/Projekt_2.pdf`, `materials/zasady_zaliczenia_projektu_v1.pdf`, `materials/harmonogram_2026_v3.pdf`
2. `PROJECT_BRIEF.md`, the genesis document. Read a specific section when needed, do not load it whole.
3. `docs/requirements-presentation.md`, `docs/requirements-code.md`, `docs/requirements-charts.md`, `docs/presentation-style.md`
4. `.claude/agents/*.md`

Changes flow downward only. Edit the brief first, then `docs/` and the agent files (brief 5.2).

## Orchestration protocol

1. The main session is the orchestrator. It delegates through task cards (brief 2.4). Code goes to `coder`, then `code-reviewer`. Slides go to `latex-assistant`, then `presentation-reviewer`.
2. The orchestrator runs the verification itself (`make`, `pdffonts`, `pdfimages`, `pdfinfo`, `pdftoppm`, the code checks of brief 4.8) and passes the output and the PNG pages to the reviewer. Reviewers do not run anything.
3. This file and the four role files were loaded at session start. Stage 5 checks which roles are listed as agent types and logs it. A role file changed mid-session is not reloaded, so the launch prompt then says the file wins (brief 2.2).
4. Decisions taken in place of the user are logged and shown at the single stop before submission. Nothing is submitted without the user's explicit "tak" (brief 0.1, 6.3).

## Non-negotiable rules

- No hand-typed number on a slide. Every value comes from `code/out/results`. Constants from `Projekt_2.pdf` are definitions.
- `docs/ai-log.md` gets an entry after every stage and every delegated task. AI errors are logged only when real, with how they were detected.
- Commits follow `~/.claude/rules/git.md` with no AI marker. Only the orchestrator commits.
- Lecturer's starter files stay byte-identical except the list of brief 4.1.
- ZIPs are built only from the whitelists (brief 1.5) and tested by unpacking (brief 6.4).
- English for code, identifiers, commits, `docs/` and agent instructions. Polish for slides, `docs/ai-log.md`, the talk plan and talking to the user.

## Key facts

| Item | Value |
|---|---|
| Author | Bartosz Zambrzycki |
| P5 (final talk) | 2026-12-02, 11:15-13:00, group `pro_gr3a` |
| ZIP deadline | 2026-12-02 10:15, internal target 10:00 |
| eNauczanie | course 8051, assignment `P2K`, id 27574 |
| Deliverables folder | `~/Downloads/MN-Projekt2/` |
| ZIP names | `zambrzycki_projekt2_koncowa.zip`, `zambrzycki_projekt2_kod.zip` |
| Venv | `~/Metody-numeryczne/Projekt/pro2_env` |
| Starter archive | `~/enauczanie-mcp/downloads/mninf/437420/pro2_src.zip` |
