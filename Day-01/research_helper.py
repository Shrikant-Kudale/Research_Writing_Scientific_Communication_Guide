"""Day 01 helper: classify an abstract as research article or review paper."""
import re
from collections import Counter

# Cue phrases that typically signal each paper type.
RESEARCH_CUES = ["we propose", "we implement", "we evaluate", "experiment",
                 "dataset", "results show", "our method", "we measured", "prototype"]
REVIEW_CUES = ["this survey", "we review", "this review", "state of the art",
               "taxonomy", "literature", "we summarize", "overview of", "systematic"]


def count_cues(text, cues):
    """Return a Counter of cue-phrase hits (case-insensitive)."""
    lowered = text.lower()
    counts = Counter()
    for cue in cues:
        hits = len(re.findall(re.escape(cue), lowered))
        if hits:
            counts[cue] = hits
    return counts


def classify(text):
    """Compare research and review cue totals and return a verdict dict."""
    research = count_cues(text, RESEARCH_CUES)
    review = count_cues(text, REVIEW_CUES)
    r_score, v_score = sum(research.values()), sum(review.values())
    if r_score == 0 and v_score == 0:
        label = "unclear - read the full paper"
    elif r_score > 1.5 * v_score:
        label = "original research article"
    elif v_score > 1.5 * r_score:
        label = "review paper"
    else:
        label = "mixed - needs closer reading"
    return {"label": label, "research_score": r_score, "review_score": v_score,
            "research_cues": dict(research), "review_cues": dict(review)}


if __name__ == "__main__":
    samples = {
        "A": "We propose a lightweight filter and evaluate it on three datasets. Results show 12% lower error.",
        "B": "This survey reviews the state of the art and presents a taxonomy of the literature.",
    }
    for name, text in samples.items():
        print(name, classify(text))
