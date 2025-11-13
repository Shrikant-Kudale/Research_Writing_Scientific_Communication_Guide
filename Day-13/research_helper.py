"""Day 13 helper: Flesch Reading Ease, Flesch-Kincaid Grade and passive voice finder."""
import re

FILLER = ["in order to", "it is worth noting that", "due to the fact that", "it should be noted that"]
PASSIVE = re.compile(r"\b(is|are|was|were|been|being|be)\s+\w+(ed|en)\b", re.IGNORECASE)


def count_syllables(word):
    """Rough syllable estimate by counting vowel groups."""
    word = word.lower()
    groups = re.findall(r"[aeiouy]+", word)
    count = len(groups)
    if word.endswith("e") and count > 1:
        count -= 1  # silent final e
    return max(count, 1)


def readability(text):
    """Return Flesch Reading Ease and Flesch-Kincaid grade level."""
    sentences = max(len(re.findall(r"[.!?]+", text)), 1)
    words = re.findall(r"[A-Za-z']+", text)
    n_words = max(len(words), 1)
    syllables = sum(count_syllables(w) for w in words)
    fre = 206.835 - 1.015 * (n_words / sentences) - 84.6 * (syllables / n_words)
    fk = 0.39 * (n_words / sentences) + 11.8 * (syllables / n_words) - 15.59
    return {"words": n_words, "sentences": sentences, "reading_ease": round(fre, 1), "fk_grade": round(fk, 1)}


def style_flags(text):
    """Find passive constructions and filler phrases."""
    passives = [m.group(0) for m in PASSIVE.finditer(text)]
    fillers = [f for f in FILLER if f in text.lower()]
    return {"passive": passives, "filler": fillers}


if __name__ == "__main__":
    sample = ("In order to evaluate the system, the data was collected by us. "
              "We trained the model. The results were analysed.")
    print(readability(sample))
    print(style_flags(sample))
