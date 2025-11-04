# Day 04 - How to Read a Research Paper Efficiently (Keshav's Three-Pass Method)

**Date:** 2025-11-04  |  **Level:** Undergraduate / junior

## Overview

S. Keshav's three-pass approach lets you read strategically: a quick survey pass, a comprehension pass, and a re-creation pass. You stop at the pass that matches your need.

## Core Rules and Concepts

1. Pass 1 (about 5-10 minutes): read title, abstract, introduction, headings, conclusion and scan references.
2. Pass 2 (up to an hour): read carefully with figures and tables, ignore proofs, and mark unfamiliar references.
3. Pass 3 (several hours for beginners): mentally re-implement the paper and challenge every assumption.
4. After pass 1 decide: is it relevant, credible and worth another pass?
5. Write a three-sentence summary after every paper you read.

## Checklist

- [ ] I answered the 'five Cs' after pass 1: category, context, correctness, contributions, clarity
- [ ] I noted unfamiliar references after pass 2
- [ ] I summarised each paper in my own words
- [ ] I tracked reading time
- [ ] I stored notes with the citation key

## Template / Syntax Reference

```text
Reading note:
  Citation key: <author2024keyword>
  Category: <measurement | system | theory | survey>
  Context: <related papers and theory>
  Correctness: <do assumptions look valid?>
  Contributions: <list>
  Clarity: <well written?>
  Summary (3 sentences): ...
```

## Python Helper: `research_helper.py`

Keep a list of reading sessions in the same dictionary format, call `summarise()` weekly, and see which passes take longer than the suggested budget. Use `extract_headings()` on pasted text to do the pass-1 structure scan.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `statistics`

`statistics` provides mean, median and standard deviation without extra packages.

```python
import statistics as st
minutes = [8, 55, 240]
print(st.mean(minutes))  # average time per pass
```

## Practice Exercises

1. Read one paper with the three-pass method and fill the reading note.
2. Time yourself for pass 1 on five papers and compute the mean.
3. Explain the paper's contribution to a friend in 60 seconds.

## Navigation

- Previous: Day 03 - Academic Search Strategies — Boolean Queries, Google Scholar, IEEE Xplore & arXiv
- Next: Day 05 - Conducting a Systematic Literature Review & PRISMA Flow Diagrams

> Revision note (2025-11-04, pass 1): clarified wording and examples.

> Revision note (2025-11-04, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-04, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-04, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-04, pass 5): improved the structure of the examples.
