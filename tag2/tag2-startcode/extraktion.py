"""Erkennt bekannte Skills in einem Text."""

import re

from skills import SKILLS


def finde_skills(text):
    """Gibt alle Skills zurück, die als ganzes Wort im Text vorkommen."""
    return [
        skill
        for skill in SKILLS
        if re.search(r"(?<!\w)" + re.escape(skill) + r"(?!\w)", text, re.IGNORECASE)
    ]
