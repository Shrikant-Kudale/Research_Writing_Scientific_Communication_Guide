# Day 25 - Writing Constructive Rebuttal Letters & Reviewer Response Matrices

**Date:** 2025-11-25  |  **Level:** Undergraduate / junior

## Overview

A rebuttal (response) letter answers every reviewer comment politely and with evidence. A response matrix tracks each comment, your reply, the change made and its location in the revised manuscript.

## Core Rules and Concepts

1. Thank the reviewers and editor briefly, then respond to every comment, even minor ones.
2. Quote or number each comment, then write your response and show the exact change (page, section or line).
3. Stay polite when you disagree: acknowledge the concern, give evidence and explain what you changed.
4. Highlight changes in the manuscript (colour or tracked changes) and attach a clean version if required.
5. Never ignore a comment or promise changes you did not make.

## Checklist

- [ ] All comments numbered
- [ ] Each has a response and a location
- [ ] Tone is respectful
- [ ] New experiments included where requested
- [ ] Changes highlighted in the manuscript

## Template / Syntax Reference

```text
Reviewer 1, Comment 1.2: "The baselines are outdated."
Response: We thank the reviewer. We added two recent baselines [12], [13] and re-ran all experiments.
Change: Section 4.2, Table 2 (p. 6), highlighted in blue.
```

## Python Helper: `research_helper.py`

Copy each reviewer comment into `COMMENTS`, fill responses as you revise and rerun. When every status is `done`, export the Markdown table or letter into your submission system.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `collections`

`collections` provides Counter and defaultdict for counting and grouping.

```python
from collections import Counter
print(Counter(["done", "done", "open"]))
```

## Practice Exercises

1. Write a polite response to a harsh comment.
2. Build a response matrix for a mock review.
3. Respond to a comment you disagree with using evidence.

## Navigation

- Previous: Day 24 - Understanding Peer Review — Single-Blind, Double-Blind & Open Review
- Next: Day 26 - Designing High-Impact Conference Posters (Layout, Typography & Visual Hierarchy)

> Revision note (2025-11-25, pass 1): clarified wording and examples.

> Revision note (2025-11-25, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-25, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-25, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-25, pass 5): improved the structure of the examples.

> Revision note (2025-11-25, pass 6): re-read the day against the curriculum outline.
