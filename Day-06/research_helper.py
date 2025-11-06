"""Day 06 helper: write a synthesis matrix to CSV and summarise patterns."""
import csv
import io
from collections import Counter

PAPERS = [
    {"key": "smith2023", "method": "CNN", "dataset": "CIFAR-10", "metric": "accuracy", "limitation": "small images"},
    {"key": "lee2022", "method": "Transformer", "dataset": "CIFAR-10", "metric": "accuracy", "limitation": "high compute"},
    {"key": "kumar2024", "method": "CNN", "dataset": "ImageNet", "metric": "top-5", "limitation": "no ablation"},
    {"key": "chen2021", "method": "SVM", "dataset": "MNIST", "metric": "accuracy", "limitation": "small images"},
]
COLUMNS = ["key", "method", "dataset", "metric", "limitation"]


def to_csv(papers, columns):
    """Return the matrix as CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=columns)
    writer.writeheader()
    writer.writerows(papers)
    return buffer.getvalue()


def to_markdown(papers, columns):
    """Return the matrix as a Markdown table."""
    lines = ["| " + " | ".join(columns) + " |", "|" + "---|" * len(columns)]
    for p in papers:
        lines.append("| " + " | ".join(str(p[c]) for c in columns) + " |")
    return "\n".join(lines)


def patterns(papers, column):
    """Count how often each value appears in a column."""
    return Counter(p[column] for p in papers).most_common()


if __name__ == "__main__":
    print(to_markdown(PAPERS, COLUMNS))
    print("\nMost used datasets:", patterns(PAPERS, "dataset"))
    print("Common limitations:", patterns(PAPERS, "limitation"))
    top = patterns(PAPERS, "dataset")[0]
    print(f"\nSynthesis seed: {top[1]} of {len(PAPERS)} studies use {top[0]}, limiting generality.")
