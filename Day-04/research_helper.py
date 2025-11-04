"""Day 04 helper: log three-pass reading sessions and summarise them."""
import json
import re
import statistics

PASS_BUDGET_MIN = {1: 10, 2: 60, 3: 240}  # suggested upper limits in minutes


def extract_headings(text):
    """Return numbered or capitalised headings (useful for pass 1)."""
    pattern = r"^(?:\d+(?:\.\d+)*\s+)?[A-Z][A-Za-z ]{3,40}$"
    return [line.strip() for line in text.splitlines() if re.match(pattern, line.strip())]


def summarise(log):
    """Summarise a list of {'paper', 'pass', 'minutes'} dictionaries."""
    by_pass = {}
    for entry in log:
        by_pass.setdefault(entry["pass"], []).append(entry["minutes"])
    report = {}
    for p, times in sorted(by_pass.items()):
        report[p] = {
            "sessions": len(times),
            "mean_min": round(statistics.mean(times), 1),
            "over_budget": sum(t > PASS_BUDGET_MIN[p] for t in times),
        }
    return report


if __name__ == "__main__":
    sample_log = [
        {"paper": "smith2023", "pass": 1, "minutes": 9},
        {"paper": "smith2023", "pass": 2, "minutes": 70},
        {"paper": "lee2022", "pass": 1, "minutes": 7},
        {"paper": "lee2022", "pass": 3, "minutes": 210},
    ]
    print(json.dumps(summarise(sample_log), indent=2))
    sample_text = "Abstract\n1 Introduction\n2 Related Work\nsome body text here.\n3 Method"
    print("Headings:", extract_headings(sample_text))
