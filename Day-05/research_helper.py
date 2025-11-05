"""Day 05 helper: compute PRISMA flow counts from screening records."""
import csv
import io
import re
from collections import Counter

RAW_CSV = """title,stage,decision,reason
Edge AI survey,title,include,
Edge AI survey,title,include,
Fog scheduling,title,include,
Cooking robots,title,exclude,off topic
Latency models,abstract,include,
Fog scheduling,abstract,exclude,no evaluation
Latency models,fulltext,include,
"""


def normalise(title):
    """Lower-case and strip punctuation so duplicates match."""
    return re.sub(r"[^a-z0-9 ]", "", title.lower()).strip()


def prisma_counts(rows):
    """Return the numbers needed for a PRISMA flow diagram."""
    identified = sum(1 for r in rows if r["stage"] == "title")
    unique_titles = {normalise(r["title"]) for r in rows if r["stage"] == "title"}
    duplicates = identified - len(unique_titles)
    screened_out = sum(1 for r in rows if r["stage"] == "abstract" and r["decision"] == "exclude")
    reasons = Counter(r["reason"] for r in rows if r["decision"] == "exclude" and r["reason"])
    included = sum(1 for r in rows if r["stage"] == "fulltext" and r["decision"] == "include")
    return {"identified": identified, "duplicates_removed": duplicates,
            "screened": len(unique_titles), "excluded_abstract": screened_out,
            "included": included, "exclusion_reasons": dict(reasons)}


if __name__ == "__main__":
    rows = list(csv.DictReader(io.StringIO(RAW_CSV)))
    counts = prisma_counts(rows)
    print("Identification : identified =", counts["identified"], "| duplicates =", counts["duplicates_removed"])
    print("Screening      : screened =", counts["screened"], "| excluded at abstract =", counts["excluded_abstract"])
    print("Included       : final studies =", counts["included"])
    print("Reasons        :", counts["exclusion_reasons"])
