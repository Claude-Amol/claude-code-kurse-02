"""Vergleicht eine Stellenanzeige mit einem Profil.

Aufruf: python analyzer.py ANZEIGE [--profil PROFIL]
"""

import sys

from extraktion import finde_skills
from matching import vergleiche

STANDARD_PROFIL = "profil.md"


def lies_datei(pfad):
    with open(pfad, encoding="utf-8") as datei:
        return datei.read()


def formatiere(skills):
    return ", ".join(sorted(skills)) if skills else "-"


def main():
    anzeige_pfad = sys.argv[1]
    profil_pfad = STANDARD_PROFIL
    if len(sys.argv) > 3 and sys.argv[2] == "--profil":
        profil_pfad = sys.argv[3]

    anzeige = lies_datei(anzeige_pfad)
    profil = lies_datei(profil_pfad)

    erfuellt, fehlend, prozent = vergleiche(finde_skills(anzeige), finde_skills(profil))

    print(f"Stelle:   {anzeige.splitlines()[0]}")
    print(f"Passung:  {prozent} %")
    print(f"Erfüllt:  {formatiere(erfuellt)}")
    print(f"Fehlt:    {formatiere(fehlend)}")


if __name__ == "__main__":
    main()
