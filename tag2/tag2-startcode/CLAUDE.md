# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

`analyzer.py` compares a job ad with a skill profile and prints the match in percent. It is messy on purpose: refactor it without changing its (German) output.

## Commands

```bash
cp -n profil_beispiel.md profil.md    # create the profile if missing
python analyzer.py anzeigen/02_devops_muenchen.txt --profil profil.md
python -m pytest                      # no tests exist yet
python -m pytest tests/test_x.py::test_name
```

Before and after refactoring, run all ads in `anzeigen/` and `diff` the outputs. They must be identical.

## Gotchas

- Importing `analyzer` runs the program (no `__main__` guard). Fix this before writing tests.
- `--profil` only works directly after the ad path.
- Skills match whole words only: "SQL" does not match "PostgreSQL".

## Rules

- After every code change, run the tests with `python -m pytest`.
- `profil.md` contains personal data and is never committed.
