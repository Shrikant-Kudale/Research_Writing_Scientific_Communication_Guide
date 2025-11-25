"""Day 25 helper: build a reviewer response matrix and track completion."""
from collections import Counter

COMMENTS = [
    {"id": "R1.1", "comment": "Baselines are outdated.", "response": "Added two recent baselines and re-ran all experiments.",
     "location": "Sec. 4.2, Table 2", "status": "done"},
    {"id": "R1.2", "comment": "Statistical tests are missing.", "response": "Added Welch's t-test with p-values.",
     "location": "Sec. 4.3", "status": "done"},
    {"id": "R2.1", "comment": "Dataset is small.", "response": "",
     "location": "", "status": "open"},
]


def to_markdown(comments):
    """Return the response matrix as a Markdown table."""
    lines = ["| ID | Reviewer comment | Our response | Location | Status |", "|---|---|---|---|---|"]
    for c in comments:
        lines.append(f"| {c['id']} | {c['comment']} | {c['response'] or '-'} | {c['location'] or '-'} | {c['status']} |")
    return "\n".join(lines)


def progress(comments):
    """Return a Counter of statuses and the percentage completed."""
    counts = Counter(c["status"] for c in comments)
    pct = round(100 * counts.get("done", 0) / len(comments))
    return counts, pct


def letter(comments, editor="Editor"):
    """Create a plain-text response letter skeleton."""
    out = [f"Dear {editor} and Reviewers,", "", "Thank you for your constructive feedback. We respond to each comment below.", ""]
    for c in comments:
        out += [f"{c['id']}: {c['comment']}", f"Response: {c['response'] or 'TO BE WRITTEN'}",
                f"Change: {c['location'] or 'n/a'}", ""]
    out.append("Sincerely,\nThe Authors")
    return "\n".join(out)


if __name__ == "__main__":
    print(to_markdown(COMMENTS))
    counts, pct = progress(COMMENTS)
    print(f"\nProgress: {dict(counts)} ({pct}% done)\n")
    print(letter(COMMENTS))
