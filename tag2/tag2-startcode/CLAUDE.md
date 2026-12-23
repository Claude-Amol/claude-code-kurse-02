# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

`analyzer.py` compares a job ad with a skill profile and prints the match in percent. Output, identifiers, docstrings and comments are German.

## Structure

- `analyzer.py`: entry point. Parses arguments, reads the files, prints the result.
- `extraktion.py`: `finde_skills(text)` returns the known skills found in a text. Used for both ad and profile.
- `matching.py`: `vergleiche(gefordert, vorhanden)` returns fulfilled skills, missing skills and the percentage. No I/O.
- `skills.py`: `SKILLS`, the list of known skills. Add new skills here only.
- `test_analyzer.py`: characterization tests. They run `analyzer.py` as a subprocess against every ad in `anzeigen/` with `profil_beispiel.md`.

## Commands

```bash
cp -n profil_beispiel.md profil.md    # create the profile if missing
python analyzer.py anzeigen/02_devops_muenchen.txt --profil profil.md
python -m pytest
python -m pytest -k devops            # tests for a single ad
```

## Gotchas

- `--profil` only works directly after the ad path; anywhere else it is silently ignored. The default is `profil.md`.
- Skills match whole words only: "SQL" does not match "PostgreSQL".
- `round()` rounds .5 to the even number: 62.5 becomes 62.
- The tests compare the exact output. Changing `SKILLS`, the output format, `anzeigen/` or `profil_beispiel.md` can break them; update the expected output only if the change is intended.

## Rules

- Always answer the user in English, even though the code and files in this project are in German.
- After every code change, run the tests with `python -m pytest`.
- Refactoring must not change the output.
- `profil.md` contains personal data and is never committed.
