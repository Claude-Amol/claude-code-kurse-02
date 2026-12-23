"""Findet Skills in einem Text (Stellenanzeige oder Profil)."""
import re

from skills import KANN_MARKER, SKILLS, SYNONYME


def _kommt_vor(begriff, text):
    """True, wenn begriff als ganzes Wort im Text steht (Groß-/Kleinschreibung egal)."""
    muster = r"(?<![\w])" + re.escape(begriff) + r"(?![\w])"
    return re.search(muster, text, re.IGNORECASE) is not None


def finde_skills(text):
    """Gibt die Menge der Skills zurück, die im Text vorkommen."""
    gefunden = {skill for skill in SKILLS if _kommt_vor(skill, text)}
    for synonym, skill in SYNONYME.items():
        if _kommt_vor(synonym, text):
            gefunden.add(skill)
    return gefunden


def finde_anforderungen(text):
    """Gibt die Muss- und die Kann-Skills einer Anzeige als zwei Mengen zurück.

    Kann sind Skills aus Zeilen mit einem KANN_MARKER. Steht ein Skill auch in
    einer anderen Zeile, zählt er als Muss.
    """
    muss, kann = set(), set()
    for zeile in text.splitlines():
        ist_kann = any(_kommt_vor(marker, zeile) for marker in KANN_MARKER)
        (kann if ist_kann else muss).update(finde_skills(zeile))
    return muss, kann - muss
