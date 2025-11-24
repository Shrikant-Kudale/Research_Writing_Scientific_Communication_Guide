"""Day 24 helper: aggregate reviewer scores and suggest a decision category."""
import statistics

CRITERIA = ["novelty", "soundness", "clarity", "significance", "reproducibility"]
REVIEW_MODELS = {
    "single-blind": {"reviewers_know_authors": True, "authors_know_reviewers": False},
    "double-blind": {"reviewers_know_authors": False, "authors_know_reviewers": False},
    "open": {"reviewers_know_authors": True, "authors_know_reviewers": True},
}


def reviewer_mean(scores):
    """Average of one reviewer's criterion scores (1-5)."""
    return statistics.mean(scores[c] for c in CRITERIA)


def decide(reviews):
    """Return mean, spread and a suggested decision from several reviews."""
    means = [reviewer_mean(r) for r in reviews]
    overall = statistics.mean(means)
    spread = statistics.stdev(means) if len(means) > 1 else 0.0
    if overall >= 4.0:
        decision = "accept"
    elif overall >= 3.3:
        decision = "minor revision"
    elif overall >= 2.5:
        decision = "major revision"
    else:
        decision = "reject"
    note = "reviewers disagree - expect discussion" if spread > 0.8 else "reviewers broadly agree"
    return {"overall": round(overall, 2), "spread": round(spread, 2), "decision": decision, "note": note}


if __name__ == "__main__":
    reviews = [
        {"novelty": 3, "soundness": 4, "clarity": 4, "significance": 3, "reproducibility": 2},
        {"novelty": 4, "soundness": 3, "clarity": 3, "significance": 4, "reproducibility": 3},
        {"novelty": 2, "soundness": 3, "clarity": 4, "significance": 3, "reproducibility": 2},
    ]
    print(decide(reviews))
    for model, info in REVIEW_MODELS.items():
        print(f"{model:13s} {info}")
