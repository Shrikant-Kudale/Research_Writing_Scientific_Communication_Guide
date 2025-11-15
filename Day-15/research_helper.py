"""Day 15 helper: validate a .bib file for required fields and duplicate keys."""
import re
from collections import Counter

REQUIRED = {
    "article": ["author", "title", "journal", "year"],
    "inproceedings": ["author", "title", "booktitle", "year"],
    "book": ["author", "title", "publisher", "year"],
    "misc": ["title", "year"],
}
ENTRY = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,(.*?)^\}", re.S | re.M)
FIELD = re.compile(r"^\s*(\w+)\s*=\s*[{\"](.*)[}\"],?\s*$", re.M)


def parse_bib(text):
    """Return a list of (type, key, fields_dict) for each entry."""
    entries = []
    for match in ENTRY.finditer(text):
        entry_type, key, body = match.group(1).lower(), match.group(2), match.group(3)
        fields = {name.lower(): value for name, value in FIELD.findall(body)}
        entries.append((entry_type, key, fields))
    return entries


def validate(entries):
    """Return a list of human-readable problems."""
    problems = []
    for key, count in Counter(k for _, k, _ in entries).items():
        if count > 1:
            problems.append(f"duplicate key: {key}")
    for entry_type, key, fields in entries:
        for needed in REQUIRED.get(entry_type, []):
            if needed not in fields:
                problems.append(f"{key}: missing '{needed}'")
        if "doi" not in fields:
            problems.append(f"{key}: no DOI (recommended)")
    return problems


if __name__ == "__main__":
    sample = """@article{smith2023,
  author = {Smith, John},
  title = {Edge caching},
  year = {2023}
}

@inproceedings{lee2022,
  author = {Lee, Ana},
  title = {Fog scheduling},
  booktitle = {Proc. ICC},
  year = {2022},
  doi = {10.1000/xyz}
}
"""
    entries = parse_bib(sample)
    print(f"Parsed {len(entries)} entries")
    for issue in validate(entries):
        print(" -", issue)
