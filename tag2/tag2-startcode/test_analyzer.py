"""Charakterisierungstests: halten die aktuelle Ausgabe von analyzer.py fest.

Das Programm wird wie auf der Kommandozeile gestartet. Interne Funktionen
werden bewusst nicht importiert, damit die Tests ein Refactoring überstehen.
"""

import os
import subprocess
import sys
from pathlib import Path

import pytest

PROJEKT = Path(__file__).resolve().parent

ERWARTETE_AUSGABEN = {
    "01_python_entwickler_leipzig.txt": """\
Stelle:   Python-Entwickler (m/w/d), Leipzig oder remote
Passung:  67 %
Erfüllt:  Git, Linux, Python, SQL
Fehlt:    FastAPI, PostgreSQL
Kann:     erfüllt: Docker; fehlt: CI/CD
""",
    "02_devops_muenchen.txt": """\
Stelle:   DevOps Engineer (m/w/d), München
Passung:  43 %
Erfüllt:  Docker, Linux, Python
Fehlt:    Bash, CI/CD, Kubernetes, Terraform
Kann:     erfüllt: -; fehlt: AWS
""",
    "03_data_analyst_hamburg.txt": """\
Stelle:   Data Analyst (m/w/d), Hamburg
Passung:  40 %
Erfüllt:  Python, SQL
Fehlt:    Power BI, Tableau, pandas
Kann:     -
""",
    "04_fachinformatiker_koeln.txt": """\
Stelle:   Fachinformatiker Anwendungsentwicklung (m/w/d), Köln
Passung:  50 %
Erfüllt:  Git, SQL, Scrum
Fehlt:    Java, JavaScript, MySQL
Kann:     -
""",
    "05_ki_entwickler_berlin.txt": """\
Stelle:   KI-Entwickler (m/w/d) mit Schwerpunkt LLM-Anwendungen, Berlin oder remote
Passung:  75 %
Erfüllt:  Docker, Git, Python
Fehlt:    CI/CD
Kann:     erfüllt: -; fehlt: AWS, Azure, TypeScript
""",
}


@pytest.mark.parametrize("anzeige, erwartet", ERWARTETE_AUSGABEN.items())
def test_ausgabe_mit_beispielprofil(anzeige, erwartet):
    ergebnis = subprocess.run(
        [
            sys.executable,
            "analyzer.py",
            f"anzeigen/{anzeige}",
            "--profil",
            "profil_beispiel.md",
        ],
        cwd=PROJEKT,
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        capture_output=True,
        encoding="utf-8",
        timeout=30,
    )

    assert ergebnis.returncode == 0, ergebnis.stderr
    assert ergebnis.stdout == erwartet
    assert ergebnis.stderr == ""

