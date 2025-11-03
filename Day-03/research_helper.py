"""Day 03 helper: build Boolean search queries for several academic databases."""
import json
from datetime import date

# Each concept is a list of synonyms; concepts are joined with AND.
CONCEPTS = {
    "topic": ["edge computing", "fog computing"],
    "problem": ["latency", "delay"],
    "method": ["deep learning", "neural network"],
}


def quote(term):
    """Wrap multi-word terms in quotes so they are searched as phrases."""
    return f'"{term}"' if " " in term else term


def group(terms, field=None):
    """Join synonyms with OR; optionally prefix each with a field label."""
    parts = []
    for t in terms:
        parts.append(f"{field}:{quote(t)}" if field else quote(t))
    return "(" + " OR ".join(parts) + ")"


def build_queries(concepts):
    """Return a dict of database -> query string."""
    values = list(concepts.values())
    generic = " AND ".join(group(v) for v in values)
    arxiv = " AND ".join(group(v, "abs") for v in values)
    ieee = " AND ".join(
        "(" + " OR ".join(f'"All Metadata":{quote(t)}' for t in v) + ")" for v in values
    )
    scholar = " ".join(quote(v[0]) for v in values)  # Scholar ignores long OR chains
    return {"generic": generic, "arxiv": arxiv, "ieee": ieee, "scholar": scholar}


if __name__ == "__main__":
    queries = build_queries(CONCEPTS)
    for db, q in queries.items():
        print(f"{db:8s}: {q}")
    log = {"date": date.today().isoformat(), "queries": queries}
    print("\nSearch log (copy into your notes):")
    print(json.dumps(log, indent=2))
