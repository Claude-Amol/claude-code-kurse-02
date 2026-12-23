import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest

from extraktion import finde_anforderungen, finde_skills
from matching import passung, vergleiche
from analyzer import analysiere, main


def test_findet_python():
    assert "Python" in finde_skills("Erfahrung mit Python")


def test_java_nicht_in_javascript():
    assert finde_skills("Wir nutzen JavaScript") == {"JavaScript"}


def test_gross_kleinschreibung_egal():
    assert "Python" in finde_skills("python und git")


def test_vergleiche():
    erfuellt, fehlt = vergleiche({"A", "B", "C"}, {"A", "B"})
    assert erfuellt == {"A", "B"} and fehlt == {"C"}


def test_passung_rundet():
    assert passung({"A", "B"}, {"A", "B", "C"}) == 67


def test_passung_ohne_anforderungen():
    assert passung(set(), set()) is None


def test_analyse_leipzig():
    with open("anzeigen/01_python_entwickler_leipzig.txt", encoding="utf-8") as f:
        anzeige = f.read()
    with open("profil_beispiel.md", encoding="utf-8") as f:
        profil = f.read()
    assert analysiere(anzeige, profil)["passung"] == 67


def test_synonym_k8s():
    assert "Kubernetes" in finde_skills("Betrieb von K8s-Clustern")


def test_synonym_js_nicht_in_json():
    assert "JavaScript" not in finde_skills("Daten im JSON-Format")


def test_synonym_postgres():
    assert "PostgreSQL" in finde_skills("Datenbank: Postgres")


@pytest.mark.parametrize("zeile", [
    "- Wünschenswert: Docker",
    "- Von Vorteil: Docker",
    "- wünschenswert: Docker",
    "- Kenntnisse in Docker sind von Vorteil",
])
def test_marker_macht_skill_zu_kann(zeile):
    assert finde_anforderungen("- Python\n" + zeile) == ({"Python"}, {"Docker"})


def test_muss_hat_vorrang_vor_kann():
    text = "- Wünschenswert: Docker, AWS\n- Docker"
    assert finde_anforderungen(text) == ({"Docker"}, {"AWS"})


def test_marker_gilt_nur_fuer_seine_zeile():
    text = "- Wünschenswert: Docker\n- Git"
    assert finde_anforderungen(text) == ({"Git"}, {"Docker"})


def test_fehlende_kann_skills_senken_passung_nicht():
    ergebnis = analysiere("Stelle\n- Python\n- Von Vorteil: AWS, Git", "Python, Git")
    assert ergebnis["passung"] == 100
    assert ergebnis["fehlt"] == []
    assert ergebnis["kann_erfuellt"] == ["Git"]
    assert ergebnis["kann_fehlt"] == ["AWS"]


def test_ausgabe_ohne_muss_anforderungen(tmp_path, capsys):
    anzeige = tmp_path / "anzeige.txt"
    anzeige.write_text("Stelle\n- Wünschenswert: Docker, Git", encoding="utf-8")
    profil = tmp_path / "profil_test.md"
    profil.write_text("Docker, Git", encoding="utf-8")

    main(["analyzer.py", str(anzeige), "--profil", str(profil)])

    assert capsys.readouterr().out == (
        "Stelle:   Stelle\n"
        "Passung:  - (keine Muss-Anforderungen erkannt)\n"
        "Erfüllt:  -\n"
        "Fehlt:    -\n"
        "Kann:     erfüllt: Docker, Git; fehlt: -\n"
    )
