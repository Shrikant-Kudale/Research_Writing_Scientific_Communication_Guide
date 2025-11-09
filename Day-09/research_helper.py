"""Day 09 helper: tag sentences of an introduction with CARS moves."""
import re
from collections import Counter

CUES = {
    "Move 1 (territory)": [r"\bis (widely )?(used|important)\b", r"\brecent(ly)?\b", r"\bhas (attracted|received)\b", r"\bincreasing\b"],
    "Move 2 (niche)": [r"\bhowever\b", r"\bremains? (unclear|unexplored)\b", r"\blimited\b", r"\bfew (studies|works)\b", r"\blittle (is known|attention)\b"],
    "Move 3 (occupy)": [r"\bthis (paper|work|study)\b", r"\bwe (propose|present|introduce|show)\b", r"\bour (main )?contributions?\b", r"\borganised as follows\b"],
}


def split_sentences(text):
    """Split on sentence-ending punctuation followed by whitespace."""
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]


def tag_move(sentence):
    """Return the first CARS move whose cues match, else 'untagged'."""
    lowered = sentence.lower()
    for move, patterns in CUES.items():
        if any(re.search(p, lowered) for p in patterns):
            return move
    return "untagged"


def analyse(text):
    """Return a list of (move, sentence) and a Counter of moves."""
    tagged = [(tag_move(s), s) for s in split_sentences(text)]
    return tagged, Counter(m for m, _ in tagged)


if __name__ == "__main__":
    intro = ("Edge computing has attracted increasing attention. "
             "However, few studies examine energy use under bursty workloads. "
             "This paper proposes an energy-aware scheduler. "
             "We show a 15% energy saving.")
    tagged, counts = analyse(intro)
    for move, sentence in tagged:
        print(f"[{move}] {sentence}")
    missing = [m for m in CUES if m not in counts]
    print("\nMissing moves:", missing if missing else "none - all three CARS moves present")
