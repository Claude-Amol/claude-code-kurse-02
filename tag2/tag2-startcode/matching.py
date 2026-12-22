"""Vergleicht geforderte mit vorhandenen Skills."""


def vergleiche(gefordert, vorhanden):
    """Gibt erfüllte Skills, fehlende Skills und die Passung in Prozent zurück."""
    erfuellt = [skill for skill in gefordert if skill in vorhanden]
    fehlend = [skill for skill in gefordert if skill not in vorhanden]
    # round() rundet bei genau ,5 zur geraden Zahl: 62,5 wird 62.
    prozent = round(100 * len(erfuellt) / len(gefordert)) if gefordert else 0
    return erfuellt, fehlend, prozent
