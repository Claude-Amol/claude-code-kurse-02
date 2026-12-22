from matching import passung, fehlende, normalisiere


def test_passung_alles_erfuellt():
    assert passung(["Python", "Git"], ["Python", "Git", "SQL"]) == 100


def test_fehlende():
    assert fehlende(["SQL", "Docker"], ["SQL"]) == ["Docker"]


# Fehler 1: leere Eingabe

def test_passung_ohne_anforderungen_ist_100():
    """Nichts gefordert heißt: nichts fehlt."""
    assert passung([], ["Python"]) == 100


# Fehler 2: Rundung

def test_passung_rundet_auf():
    assert passung(["Python", "Git", "SQL"], ["Python", "Git"]) == 67


def test_passung_rundet_ab():
    assert passung(["Python", "Git", "SQL"], ["Python"]) == 33


# Fehler 3: Groß- und Kleinschreibung

def test_passung_ignoriert_gross_und_kleinschreibung():
    assert passung(["Python", "SQL"], ["python", "sql"]) == 100


def test_fehlende_ignoriert_gross_und_kleinschreibung():
    """Die Schreibweise aus der Anzeige bleibt in der Ausgabe erhalten."""
    assert fehlende(["Python", "Docker"], ["python"]) == ["Docker"]


def test_normalisiere_ignoriert_gross_und_kleinschreibung():
    """Die erste Schreibweise gewinnt."""
    assert normalisiere([" Python ", "python", "Git"]) == ["Python", "Git"]


def test_fehlende_sortiert_ohne_gross_und_kleinschreibung():
    assert fehlende(["SQL", "docker"], []) == ["docker", "SQL"]
