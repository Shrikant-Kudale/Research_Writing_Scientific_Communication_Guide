"""Day 23 helper: score a repository against a FAIR-style checklist and print badges."""
from pathlib import Path

CHECKS = {
    "Findable": ["CITATION.cff", "README.md"],
    "Accessible": ["LICENSE"],
    "Interoperable": ["requirements.txt", "environment.yml"],
    "Reusable": ["LICENSE", "README.md", "data"],
}
BADGES = {
    "license": "![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)",
    "available": "![Artifact: Available](https://img.shields.io/badge/Artifact-Available-brightgreen)",
    "reusable": "![Artifact: Reusable](https://img.shields.io/badge/Artifact-Reusable-blue)",
}


def check_repo(root="."):
    """Return {principle: (present, missing)} for files found under root."""
    base = Path(root)
    report = {}
    for principle, names in CHECKS.items():
        present = [n for n in names if (base / n).exists()]
        missing = [n for n in names if n not in present]
        report[principle] = (present, missing)
    return report


def score(report):
    """Percentage of principles that have at least one required item present."""
    ok = sum(1 for present, _ in report.values() if present)
    return round(100 * ok / len(report))


def suggest_badges(report):
    """Pick badges supported by the files that exist."""
    chosen = []
    if (Path(".") / "LICENSE").exists():
        chosen.append(BADGES["license"])
    if score(report) >= 50:
        chosen.append(BADGES["available"])
    if score(report) == 100:
        chosen.append(BADGES["reusable"])
    return chosen


if __name__ == "__main__":
    result = check_repo(".")
    for principle, (present, missing) in result.items():
        print(f"{principle:14s} present={present} missing={missing}")
    print("FAIR-style score:", score(result), "%")
    print("\n".join(suggest_badges(result)) or "No badges yet - add a LICENSE and README.")
