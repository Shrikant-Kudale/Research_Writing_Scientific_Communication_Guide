# Day 05 - Conducting a Systematic Literature Review & PRISMA Flow Diagrams

**Date:** 2025-11-05  |  **Level:** Undergraduate / junior

## Overview

A systematic literature review follows a documented protocol so that others can repeat it. PRISMA 2020 describes reporting the flow of records through identification, screening and inclusion.

## Core Rules and Concepts

1. Write a protocol first: research questions, databases, search strings, inclusion and exclusion criteria.
2. Identification: collect records, then remove duplicates and record the count.
3. Screening: screen titles and abstracts, then full texts, noting exclusion reasons.
4. Included: report the final number of studies in the synthesis.
5. Every number in the PRISMA flow diagram must reconcile with the previous box.

## Checklist

- [ ] Protocol written before searching
- [ ] Duplicates removed and counted
- [ ] Exclusion reasons recorded
- [ ] Two reviewers screened or a spot-check was done
- [ ] PRISMA numbers reconcile

## Template / Syntax Reference

```text
PRISMA flow (text form)
Identification : records identified (n = ...), duplicates removed (n = ...)
Screening      : records screened (n = ...), records excluded (n = ...)
Eligibility    : full texts assessed (n = ...), excluded with reasons (n = ...)
Included       : studies included in synthesis (n = ...)
```

## Python Helper: `research_helper.py`

Export your screening spreadsheet to CSV with columns `title,stage,decision,reason`, paste it into `RAW_CSV` (or read from a file with `open()`), and use the printed numbers to fill your PRISMA diagram.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `csv`

`csv` provides reading and writing tabular results.

```python
import csv, io
rows = list(csv.DictReader(io.StringIO("title,decision\nA,include\nB,exclude")))
print(rows[0]["decision"])
```

## Practice Exercises

1. Write a protocol with five inclusion and five exclusion criteria.
2. Screen 20 titles and record reasons.
3. Draw a PRISMA flow diagram by hand using your counts.

## Navigation

- Previous: Day 04 - How to Read a Research Paper Efficiently (Keshav's Three-Pass Method)
- Next: Day 06 - Literature Synthesis Matrices — Comparing Baselines, Datasets & Limitations

> Revision note (2025-11-05, pass 1): clarified wording and examples.

> Revision note (2025-11-05, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-05, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-05, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-05, pass 5): improved the structure of the examples.
