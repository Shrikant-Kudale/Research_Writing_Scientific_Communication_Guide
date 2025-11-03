# Day 03 - Academic Search Strategies — Boolean Queries, Google Scholar, IEEE Xplore & arXiv

**Date:** 2025-11-03  |  **Level:** Undergraduate / junior

## Overview

Good literature searches use controlled concepts, synonyms and Boolean operators. You will build a query from concept groups and adapt it to the syntax of Google Scholar, IEEE Xplore and arXiv.

## Core Rules and Concepts

1. Split your topic into 2-4 concepts; list synonyms for each concept.
2. Join synonyms with OR inside parentheses, and join concepts with AND.
3. Use quotation marks for exact phrases and NOT sparingly to exclude noise.
4. Google Scholar: use quotes and the 'Since year' filter; IEEE Xplore: use Command Search with fields; arXiv: use field prefixes such as `ti:` and `abs:`.
5. Record the query, database, date and number of hits so the search is reproducible.

## Checklist

- [ ] Each concept has at least two synonyms
- [ ] I searched at least three sources
- [ ] I saved query strings and dates
- [ ] I used backward and forward citation chasing
- [ ] I exported results to a reference manager

## Template / Syntax Reference

```text
Generic Boolean query:
  ("edge computing" OR "fog computing") AND (latency OR delay) AND ("deep learning" OR "neural network")

arXiv:   abs:"edge computing" AND abs:latency
IEEE:    ("All Metadata":"edge computing") AND ("All Metadata":latency)
Scholar: "edge computing" latency "deep learning" -survey
```

## Python Helper: `research_helper.py`

Replace `CONCEPTS` with your topic, run the script, and paste each query into the matching database. Save the JSON log with your results counts.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `json`

`json` provides storing configuration and logs in a portable format.

```python
import json
log = {"db": "arXiv", "query": "abs:latency", "hits": 42}
print(json.dumps(log, indent=2))
```

## Practice Exercises

1. Create a three-concept query for your topic and run it on two databases.
2. Compare the number of hits with and without synonyms.
3. Perform a forward-citation search on one key paper.

## Navigation

- Previous: Day 02 - Identifying a Research Gap & Formulating Testable Research Questions
- Next: Day 04 - How to Read a Research Paper Efficiently (Keshav's Three-Pass Method)

> Revision note (2025-11-03, pass 1): clarified wording and examples.

> Revision note (2025-11-03, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-03, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-03, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-03, pass 5): improved the structure of the examples.

> Revision note (2025-11-03, pass 6): re-read the day against the curriculum outline.
