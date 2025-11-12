"""Day 12 helper: scan Discussion text for overclaiming, hedging and limitation language."""
import re
from collections import Counter

OVERCLAIM = ["prove", "proves", "proven", "always", "never", "obviously", "clearly", "undoubtedly", "revolutionary"]
HEDGES = ["suggests", "may", "might", "appears", "indicates", "likely", "could", "possibly"]
LIMIT_CUES = ["limitation", "limited", "small sample", "future work", "did not", "cannot", "restricted"]


def count_terms(text, terms):
    """Count whole-word occurrences of each term."""
    lowered = text.lower()
    found = Counter()
    for term in terms:
        n = len(re.findall(rf"\b{re.escape(term)}\b", lowered))
        if n:
            found[term] = n
    return found


def review_discussion(text):
    """Return a list of suggestions for the author."""
    tips = []
    over = count_terms(text, OVERCLAIM)
    hedge = count_terms(text, HEDGES)
    limit = count_terms(text, LIMIT_CUES)
    if over:
        tips.append(f"Soften overclaims: {dict(over)}")
    if not hedge:
        tips.append("No hedging verbs found; check that claims match the evidence")
    if not limit:
        tips.append("No limitations detected; add a Limitations paragraph")
    if "future" not in text.lower():
        tips.append("Add a future work sentence")
    return tips or ["Discussion language looks balanced"]


if __name__ == "__main__":
    sample = ("Our method clearly proves that caching always lowers latency. "
              "The improvement may depend on traffic patterns.")
    for tip in review_discussion(sample):
        print("-", tip)
