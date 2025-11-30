"""Day 30 capstone helper: pre-submission checks for a plain-text paper draft."""
import difflib
import re

SECTIONS = ["abstract", "introduction", "methods", "results", "discussion", "conclusion", "references"]


def syllables(word):
    """Rough syllable count by vowel groups."""
    count = len(re.findall(r"[aeiouy]+", word.lower()))
    return max(count - (1 if word.lower().endswith("e") and count > 1 else 0), 1)


def readability(text):
    """Flesch Reading Ease and Flesch-Kincaid grade."""
    words = re.findall(r"[A-Za-z']+", text)
    sentences = max(len(re.findall(r"[.!?]+", text)), 1)
    n = max(len(words), 1)
    syl = sum(syllables(w) for w in words)
    return (round(206.835 - 1.015 * n / sentences - 84.6 * syl / n, 1),
            round(0.39 * n / sentences + 11.8 * syl / n - 15.59, 1))


def check_sections(text):
    """Find missing sections, tolerating small heading typos."""
    heads = [h.lower() for h in re.findall(r"^\d*\.?\s*([A-Za-z]+)\s*$", text, re.M)]
    missing = []
    for section in SECTIONS:
        if not difflib.get_close_matches(section, heads, n=1, cutoff=0.8):
            missing.append(section)
    return missing


def check_citations(text):
    """Compare in-text [n] citations with entries listed in the reference section."""
    cited = {int(n) for group in re.findall(r"\[([\d, ]+)\]", text.split("References")[0]) for n in re.findall(r"\d+", group)}
    listed = {int(n) for n in re.findall(r"^\[(\d+)\]", text.split("References")[-1], re.M)}
    return sorted(cited - listed), sorted(listed - cited)


if __name__ == "__main__":
    draft = ("Abstract\nWe test caching [1].\nIntroduction\nCaching helps [1], [2].\nMethods\nWe ran tests.\n"
             "Resutls\nHit rate rose 12%.\nDiscussion\nThis suggests gains.\nConclusion\nCaching works.\n"
             "References\n[1] A. Author, Title, 2023.\n")
    print("Missing sections:", check_sections(draft))
    print("Readability (FRE, FK):", readability(draft))
    uncited_missing, unused = check_citations(draft)
    print("Cited but not listed:", uncited_missing, "| Listed but not cited:", unused)
