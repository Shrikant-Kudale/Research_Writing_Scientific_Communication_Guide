"""Day 08 helper: analyse a title and abstract and suggest keywords."""
import re
from collections import Counter

STOPWORDS = set("a an the of for in on and or to with by from is are was were we this that these those using based our it as at be can".split())


def words(text):
    """Lower-case word tokens without punctuation."""
    return re.findall(r"[a-z][a-z\-]+", text.lower())


def suggest_keywords(title, abstract, k=6):
    """Pick frequent abstract words that do not already appear in the title."""
    title_words = set(words(title))
    counts = Counter(w for w in words(abstract) if w not in STOPWORDS and w not in title_words and len(w) > 3)
    return [w for w, _ in counts.most_common(k)]


def review_title(title):
    """Return simple advice about a title."""
    n = len(title.split())
    advice = []
    if n < 6:
        advice.append("title may be too short to be informative")
    if n > 18:
        advice.append("title is long; aim for 10-15 words")
    if re.search(r"\b(study of|analysis of|investigation of)\b", title.lower()):
        advice.append("replace vague phrase with the specific method or finding")
    return advice or ["title length and wording look fine"]


def review_abstract(abstract):
    """Check abstract length and presence of numbers."""
    n = len(abstract.split())
    notes = [f"{n} words" + (" (ok)" if 150 <= n <= 250 else " (outside 150-250)")]
    notes.append("contains numeric result" if re.search(r"\d", abstract) else "no numbers - add a key result")
    return notes


if __name__ == "__main__":
    title = "A Study of Edge Caching"
    abstract = ("Edge caching reduces latency for video streaming. We propose a popularity predictor and "
                "evaluate bandwidth savings across three traces. The predictor lowers backhaul traffic by 23%.")
    print(review_title(title))
    print(review_abstract(abstract))
    print("Keywords:", suggest_keywords(title, abstract))
