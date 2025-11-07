"""Day 07 helper: check IMRaD section order and balance in a plain-text draft."""
import re

EXPECTED = ["introduction", "methods", "results", "discussion"]


def split_sections(text):
    """Split text on lines that look like headings and return {name: word_count}."""
    sections, current = {}, None
    for line in text.splitlines():
        match = re.match(r"^(?:\d+\.?\s+|#+\s*)?([A-Za-z ]{4,30})$", line.strip())
        if match and match.group(1).strip().lower() in EXPECTED + ["abstract", "conclusion", "references"]:
            current = match.group(1).strip().lower()
            sections[current] = 0
        elif current:
            sections[current] += len(line.split())
    return sections


def check_imrad(sections):
    """Return a list of problems found in the draft."""
    problems = []
    found = [s for s in sections if s in EXPECTED]
    for name in EXPECTED:
        if name not in sections:
            problems.append(f"missing section: {name}")
    if found != [e for e in EXPECTED if e in found]:
        problems.append("sections are not in IMRaD order")
    total = sum(sections.values()) or 1
    for name in ("introduction", "discussion"):
        share = sections.get(name, 0) / total
        if share > 0.40:
            problems.append(f"{name} takes {share:.0%} of the text - consider trimming")
    return problems


if __name__ == "__main__":
    draft = "Abstract\nWe test X.\n1 Introduction\nContext and gap here.\n2 Methods\nWe did steps one two three.\n3 Results\nTable 1 shows numbers.\n4 Discussion\nThis means Y."
    secs = split_sections(draft)
    print("Word counts:", secs)
    issues = check_imrad(secs)
    print("Issues:", issues if issues else "none - structure looks good")
