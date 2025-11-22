# Day 22 - Bibliometric Indicators — Impact Factor, h-index, i10-index & CiteScore Calculator

**Date:** 2025-11-22  |  **Level:** Undergraduate / junior

## Overview

Bibliometric indicators summarise citation counts for authors and journals. They are useful context but limited: they depend on field, database and time window and must not replace reading the work.

## Core Rules and Concepts

1. h-index: the largest h such that the author has h papers with at least h citations each.
2. i10-index: the number of papers with at least 10 citations (used by Google Scholar).
3. Journal Impact Factor (2-year): citations in year Y to items published in Y-1 and Y-2, divided by citable items published in Y-1 and Y-2.
4. CiteScore (Scopus, 4-year window): citations over four years to documents published in those four years, divided by the number of those documents.
5. Compare indicators only within the same field and database; never use one number to judge a paper's quality.

## Checklist

- [ ] I can compute an h-index by hand
- [ ] I know the window of each journal metric
- [ ] I compare within the same field
- [ ] I checked the database used
- [ ] I do not equate venue prestige with paper quality

## Template / Syntax Reference

```text
h-index example: citations = [10, 8, 5, 4, 3]  ->  h = 4
i10-index example: citations = [25, 12, 9, 3]   ->  i10 = 2
Impact Factor = citations_in_Y_to(Y-1,Y-2 items) / citable_items(Y-1,Y-2)
```

## Python Helper: `research_helper.py`

Replace the citation list with counts from Google Scholar or Scopus for an author you study. Compare the median with the mean to see how a few highly cited papers skew the picture.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `statistics`

`statistics` provides mean, median and standard deviation without extra packages.

```python
import statistics as st
print(st.median([10, 8, 5, 4, 3]))
```

## Practice Exercises

1. Compute your supervisor's or a famous author's h-index from public counts.
2. Explain why the h-index differs between Scholar and Scopus.
3. Write three limitations of the Impact Factor.

## Navigation

- Previous: Day 21 - Authorship Criteria (CRediT Taxonomy), Conflicts of Interest & AI Disclosure
- Next: Day 23 - Open Science — Preprints, FAIR Data Principles & GitHub Artifact Badges

> Revision note (2025-11-22, pass 1): clarified wording and examples.

> Revision note (2025-11-22, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-22, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-22, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-22, pass 5): improved the structure of the examples.

> Revision note (2025-11-22, pass 6): re-read the day against the curriculum outline.
