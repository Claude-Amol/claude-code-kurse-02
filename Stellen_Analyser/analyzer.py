#!/usr/bin/env python3
"""Vergleicht eine Stellenanzeige mit einem Skill-Profil.

Aufruf:
    python analyzer.py <anzeige.txt> --profil profil.md
"""

import argparse
import re
import sys
from pathlib import Path

# Anzeigename -> Schreibweisen, die im Text gesucht werden (Groß-/Kleinschreibung egal)
SKILLS = {
    "Python": ["python"],
    "Java": ["java"],
    "JavaScript": ["javascript", "js"],
    "TypeScript": ["typescript"],
    "SQL": ["sql", "postgresql", "postgres", "mysql"],
    "Git": ["git"],
    "Linux": ["linux"],
    "Bash": ["bash", "shell"],
    "Docker": ["docker"],
    "Kubernetes": ["kubernetes", "k8s"],
    "Terraform": ["terraform"],
    "CI/CD": ["ci/cd", "github actions", "gitlab ci"],
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure"],
    "Power BI": ["power bi", "powerbi"],
    "Tableau": ["tableau"],
    "pandas": ["pandas"],
    "FastAPI": ["fastapi"],
    "REST": ["rest", "rest-api", "rest-apis"],
    "Scrum": ["scrum"],
    "LLM": ["llm", "llms", "large language models", "large language model"],
    "MCP": ["mcp"],
    "Claude Code": ["claude code"],
}


def _build_pattern(variants):
    """Regex mit eigenen Wortgrenzen: kein Buchstabe/Ziffer direkt davor oder danach.

    So trifft "SQL" in "SQL-Kenntnisse", aber "Java" nicht in "JavaScript".
    """
    parts = [r"\s+".join(map(re.escape, v.split())) for v in variants]
    return re.compile(r"(?<![\w])(?:" + "|".join(parts) + r")(?![\w])", re.IGNORECASE)


PATTERNS = {name: _build_pattern(variants) for name, variants in SKILLS.items()}


def find_skills(text):
    """Gibt die Menge der Skills zurück, die im Text vorkommen."""
    return {name for name, pattern in PATTERNS.items() if pattern.search(text)}


def job_title(text):
    """Erste nicht-leere Zeile = Stelle, zweite (falls vorhanden) = Firma."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return "(unbekannt)"
    if len(lines) > 1:
        return f"{lines[0]} – {lines[1]}"
    return lines[0]


def read_file(path):
    try:
        return Path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        sys.exit(f"Fehler: Datei nicht gefunden: {path}")
    except OSError as exc:
        sys.exit(f"Fehler beim Lesen von {path}: {exc}")


def main():
    parser = argparse.ArgumentParser(description="Passung von Stellenanzeige und Profil berechnen.")
    parser.add_argument("anzeige", help="Stellenanzeige als Textdatei")
    parser.add_argument("--profil", default="profil.md", help="Profildatei (Standard: profil.md)")
    args = parser.parse_args()

    anzeige = read_file(args.anzeige)
    profil = read_file(args.profil)

    gefordert = find_skills(anzeige)
    vorhanden = find_skills(profil)
    erfuellt = sorted(gefordert & vorhanden, key=str.lower)
    fehlend = sorted(gefordert - vorhanden, key=str.lower)

    print(f"Stelle:   {job_title(anzeige)}")
    if gefordert:
        passung = round(len(erfuellt) / len(gefordert) * 100)
        print(f"Passung:  {passung} % ({len(erfuellt)} von {len(gefordert)} Skills)")
    else:
        print("Passung:  – (keine bekannten Skills in der Anzeige gefunden)")
    print(f"Erfüllt:  {', '.join(erfuellt) or '–'}")
    print(f"Fehlend:  {', '.join(fehlend) or '–'}")


if __name__ == "__main__":
    main()
