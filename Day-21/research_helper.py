"""Day 21 helper: validate CRediT roles and generate contribution and AI statements."""
import json

CREDIT_ROLES = [
    "Conceptualization", "Data curation", "Formal analysis", "Funding acquisition",
    "Investigation", "Methodology", "Project administration", "Resources", "Software",
    "Supervision", "Validation", "Visualization", "Writing - original draft",
    "Writing - review & editing",
]


def validate(contributions):
    """Return problems: unknown roles, authors without roles, roles nobody covers."""
    problems = []
    used = set()
    for author, roles in contributions.items():
        if not roles:
            problems.append(f"{author} has no roles")
        for role in roles:
            if role not in CREDIT_ROLES:
                problems.append(f"{author}: '{role}' is not a CRediT role")
            used.add(role)
    for essential in ("Conceptualization", "Writing - original draft"):
        if essential not in used:
            problems.append(f"nobody is credited for '{essential}'")
    return problems


def contribution_statement(contributions):
    """Create the 'Author contributions' paragraph."""
    parts = [f"{author}: {', '.join(roles)}." for author, roles in contributions.items()]
    return "Author contributions (CRediT): " + " ".join(parts)


def ai_statement(tool, purpose, sections):
    """Draft an AI-use disclosure sentence."""
    return (f"{tool} was used for {purpose} in {sections}. The authors reviewed all output "
            "and take full responsibility for the content.")


if __name__ == "__main__":
    team = {
        "A. Student": ["Conceptualization", "Software", "Writing - original draft"],
        "B. Kumar": ["Supervision", "Writing - review & editing"],
        "C. Lee": ["Data curation", "Visualisation"],
    }
    print("Problems:", validate(team))
    print(contribution_statement(team))
    print(ai_statement("A generative AI assistant", "grammar checking", "Sections 1 and 2"))
    print(json.dumps(team, indent=2))
