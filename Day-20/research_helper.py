"""Day 20 helper: sentence-level similarity screening with difflib."""
import difflib
import re


def sentences(text):
    """Split text into sentences."""
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]


def normalise(sentence):
    """Lower-case and drop punctuation before comparing."""
    return re.sub(r"[^a-z0-9 ]", "", sentence.lower())


def similarity(a, b):
    """Ratio between 0 and 1 using SequenceMatcher."""
    return difflib.SequenceMatcher(None, normalise(a), normalise(b)).ratio()


def word_ngrams(text, n=4):
    """Set of word n-grams for overlap checks."""
    words = normalise(text).split()
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}


def screen(source, draft, threshold=0.75):
    """Return flagged (draft_sentence, source_sentence, score) tuples."""
    flagged = []
    for d in sentences(draft):
        for s in sentences(source):
            score = similarity(d, s)
            if score >= threshold:
                flagged.append((d, s, round(score, 2)))
    return flagged


if __name__ == "__main__":
    source = "The model reduces latency by caching popular content. Results were averaged over ten runs."
    draft = "The system reduces latency by caching popular content. We also test energy use."
    for d, s, score in screen(source, draft):
        print(f"[{score}] DRAFT: {d}\n       SOURCE: {s}")
    overlap = word_ngrams(source) & word_ngrams(draft)
    print("Shared 4-grams:", len(overlap))
    print("Overall ratio:", round(similarity(source, draft), 2))
