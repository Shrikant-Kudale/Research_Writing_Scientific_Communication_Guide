# Day 20 - Research Ethics, Plagiarism, Self-Plagiarism & Similarity Detection (`difflib`)

**Date:** 2025-11-20  |  **Level:** Undergraduate / junior

## Overview

Research integrity means honest data, proper credit and original wording. You will learn what counts as plagiarism, why recycling your own published text without disclosure is a problem, and how to measure text similarity with `difflib`.

## Core Rules and Concepts

1. Plagiarism is presenting others' words, ideas or data as your own; cite sources even when paraphrasing.
2. Self-plagiarism: reusing your published text or data without disclosure or permission.
3. Quote exactly with quotation marks and a citation, or paraphrase in your own structure and still cite.
4. Never fabricate, falsify or selectively omit data.
5. A similarity report is a screening tool; a high score needs human interpretation (quoted text, references, boilerplate).

## Checklist

- [ ] Every borrowed idea is cited
- [ ] Direct quotes are marked
- [ ] Similarity checked before submission
- [ ] Prior publications disclosed
- [ ] Raw data preserved

## Template / Syntax Reference

```text
Bad paraphrase (word swapping):
  Original: "The model reduces latency by caching popular content."
  Copy:     "The system lowers delay by storing popular content."   <- same structure, no citation

Acceptable: "Caching popular items at the edge shortens response times [3]; we extend this to video."
```

## Python Helper: `research_helper.py`

Paste an original text into `source` and your draft into `draft`. Flagged sentences should be rewritten, quoted or cited. This is a learning tool, not a replacement for institutional similarity software.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `difflib`

`difflib` provides comparing texts and measuring similarity.

```python
import difflib
print(difflib.SequenceMatcher(None, "edge cache", "edge caches").ratio())
```

## Practice Exercises

1. Paraphrase a paragraph and check it with the script.
2. Write a disclosure sentence for reused material.
3. Discuss when high similarity is acceptable (for example references).

## Navigation

- Previous: Day 19 - Scientific Data Visualization Principles — Colorblind Palettes & Chart Integrity
- Next: Day 21 - Authorship Criteria (CRediT Taxonomy), Conflicts of Interest & AI Disclosure

> Revision note (2025-11-20, pass 1): clarified wording and examples.

> Revision note (2025-11-20, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-20, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-20, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-20, pass 5): improved the structure of the examples.

> Revision note (2025-11-20, pass 6): re-read the day against the curriculum outline.
