"""Day 29 helper: lint a README for key sections and generate an ADR file."""
import re
from datetime import date

REQUIRED_SECTIONS = ["installation", "usage", "license"]
RECOMMENDED = ["contributing", "citation", "project structure", "results"]


def headings(markdown):
    """Return lower-case headings found in Markdown text."""
    return [h.strip().lower() for h in re.findall(r"^#{1,6}\s+(.*)$", markdown, re.M)]


def lint_readme(markdown):
    """Return missing required and recommended sections plus basic checks."""
    found = " ".join(headings(markdown))
    missing_required = [s for s in REQUIRED_SECTIONS if s not in found]
    missing_recommended = [s for s in RECOMMENDED if s not in found]
    has_code = "```" in markdown
    return {"missing_required": missing_required, "missing_recommended": missing_recommended,
            "has_code_example": has_code, "word_count": len(markdown.split())}


def make_adr(number, title, context, decision, consequences, status="Proposed"):
    """Return an ADR document as Markdown text."""
    return (f"# ADR {number:04d}: {title}\n\n"
            f"Status: {status} ({date.today().isoformat()})\n\n"
            f"## Context\n{context}\n\n## Decision\n{decision}\n\n## Consequences\n{consequences}\n")


if __name__ == "__main__":
    readme = "# Edge Cache Study\nShort description.\n## Installation\npip install -r requirements.txt\n## Usage\nRun the script."
    print(lint_readme(readme))
    print(make_adr(1, "Use CSV for results", "Results must load in Python and LaTeX.",
                   "Store one run per CSV row.", "Simple tooling; nested data needs JSON."))
