"""Day 02 helper: find gaps in a method x dataset coverage grid and check a question."""
from itertools import product
import re

# Each tuple is (method, dataset) already studied in the literature you read.
STUDIED = {("CNN", "MNIST"), ("CNN", "CIFAR"), ("SVM", "MNIST"), ("Transformer", "CIFAR")}
METHODS = ["CNN", "SVM", "Transformer"]
DATASETS = ["MNIST", "CIFAR", "SVHN"]


def find_gaps(studied, methods, datasets):
    """Return every (method, dataset) pair that nobody has covered yet."""
    return sorted(set(product(methods, datasets)) - set(studied))


def check_question(question):
    """Very small heuristic check for a testable research question."""
    checks = {
        "starts with a question word": bool(re.match(r"^(does|do|how|what|which|is|can)\b", question.lower())),
        "mentions a comparison": bool(re.search(r"\b(than|compared|versus|vs\.?|between)\b", question.lower())),
        "mentions a metric": bool(re.search(r"\b(accuracy|error|latency|f1|precision|recall|time|energy|cost)\b", question.lower())),
        "ends with a question mark": question.strip().endswith("?"),
    }
    score = sum(checks.values())
    return score, checks


if __name__ == "__main__":
    print("Gaps in the literature grid:")
    for method, dataset in find_gaps(STUDIED, METHODS, DATASETS):
        print(f"  - {method} on {dataset}")
    rq = "Does a Transformer reduce error compared with a CNN on SVHN?"
    score, detail = check_question(rq)
    print(f"\nRQ quality score: {score}/4")
    for name, ok in detail.items():
        print(f"  [{'x' if ok else ' '}] {name}")
