"""Stellenanzeigen-Analyzer: Wie gut passt ein Profil zu einer Stelle?

Aufruf: python analyzer.py anzeigen/01_python_entwickler_leipzig.txt --profil profil.md
"""
import sys

from extraktion import finde_anforderungen, finde_skills
from matching import passung, vergleiche


def lies(pfad):
    with open(pfad, encoding="utf-8") as datei:
        return datei.read()


def analysiere(anzeige_text, profil_text):
    muss, kann = finde_anforderungen(anzeige_text)
    profil = finde_skills(profil_text)
    erfuellt, fehlt = vergleiche(muss, profil)
    kann_erfuellt, kann_fehlt = vergleiche(kann, profil)
    return {
        "stelle": anzeige_text.splitlines()[0],
        "passung": passung(erfuellt, muss),
        "erfuellt": sorted(erfuellt),
        "fehlt": sorted(fehlt),
        "kann_erfuellt": sorted(kann_erfuellt),
        "kann_fehlt": sorted(kann_fehlt),
    }


def _liste(skills):
    return ", ".join(skills) or "-"


def _passung_text(prozent):
    if prozent is None:
        return "- (keine Muss-Anforderungen erkannt)"
    return str(prozent) + " %"


def _kann_text(erfuellt, fehlt):
    if not erfuellt and not fehlt:
        return "-"
    return "erfüllt: " + _liste(erfuellt) + "; fehlt: " + _liste(fehlt)


def main(argv):
    anzeige = argv[1]
    profil = "profil.md"
    if len(argv) > 3 and argv[2] == "--profil":
        profil = argv[3]
    ergebnis = analysiere(lies(anzeige), lies(profil))
    print("Stelle:   " + ergebnis["stelle"])
    print("Passung:  " + _passung_text(ergebnis["passung"]))
    print("Erfüllt:  " + _liste(ergebnis["erfuellt"]))
    print("Fehlt:    " + _liste(ergebnis["fehlt"]))
    print("Kann:     " + _kann_text(ergebnis["kann_erfuellt"], ergebnis["kann_fehlt"]))


if __name__ == "__main__":
    main(sys.argv)
