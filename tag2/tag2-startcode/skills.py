"""Stichwortliste der Skills, die der Analyzer erkennt."""

SKILLS = [
    "Python", "Java", "JavaScript", "TypeScript", "SQL", "Git", "Linux", "Bash",
    "Docker", "Kubernetes", "Terraform", "CI/CD", "AWS", "Azure", "pandas",
    "Power BI", "Tableau", "Scrum", "FastAPI", "PostgreSQL", "MySQL",
]

# Abkürzungen und andere Schreibweisen, die auf einen Skill zeigen
SYNONYME = {
    "K8s": "Kubernetes",
    "JS": "JavaScript",
    "Postgres": "PostgreSQL",
}

# Steht einer dieser Begriffe in einer Zeile, sind ihre Skills Kann-Anforderungen
KANN_MARKER = ["Wünschenswert", "Von Vorteil"]
