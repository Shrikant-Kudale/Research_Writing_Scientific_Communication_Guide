# Day 14 - Citation Styles — IEEE Numeric vs. APA Author-Date Rules

**Date:** 2025-11-14  |  **Level:** Undergraduate / junior

## Overview

Citation styles standardise how sources are credited. IEEE uses numbered in-text citations ordered by first appearance; APA uses author-date citations and an alphabetical reference list.

## Core Rules and Concepts

1. IEEE in-text: square-bracket numbers such as [1] or [2], [4]; the reference list is numbered in order of first citation.
2. IEEE reference: A. B. Author, "Title," Journal, vol. x, no. y, pp. a-b, Year.
3. APA in-text: (Author, Year) or Author (Year); reference list is alphabetical by surname.
4. APA reference: Author, A. B. (Year). Title of article. Journal, volume(issue), pages.
5. Follow the target venue's style guide exactly; never mix styles in one paper.

## Checklist

- [ ] Every in-text citation has a reference entry
- [ ] Every reference is cited in the text
- [ ] Style matches the venue
- [ ] DOIs included when available
- [ ] Author names formatted consistently

## Template / Syntax Reference

```text
IEEE:
[1] J. Smith and A. Lee, "Edge caching for video," IEEE Trans. Netw., vol. 12, no. 3, pp. 100-110, 2023.

APA:
Smith, J., & Lee, A. (2023). Edge caching for video. IEEE Transactions on Networking, 12(3), 100-110.
```

## Python Helper: `research_helper.py`

Edit `REFERENCE` to describe a real article and compare the printed IEEE and APA strings with the official style guide. Extend the dictionary for conference papers by adding a `booktitle` field.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `json`

`json` provides storing configuration and logs in a portable format.

```python
import json
ref = json.loads('{"title": "Edge caching", "year": 2023}')
print(ref["year"])
```

## Practice Exercises

1. Format five references in both IEEE and APA.
2. Find and fix mistakes in a messy reference list.
3. Check that every in-text citation in a draft appears in the list.

## Navigation

- Previous: Day 13 - Academic Tone, Conciseness, Active vs. Passive Voice & Readability Metrics (Flesch-Kincaid)
- Next: Day 15 - Managing References with BibTeX & Automated `.bib` Validator in Python

> Revision note (2025-11-14, pass 1): clarified wording and examples.

> Revision note (2025-11-14, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-14, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-14, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-14, pass 5): improved the structure of the examples.

> Revision note (2025-11-14, pass 6): re-read the day against the curriculum outline.
