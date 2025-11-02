# Day 02 - Identifying a Research Gap & Formulating Testable Research Questions

**Date:** 2025-11-02  |  **Level:** Undergraduate / junior

## Overview

A research gap is a specific, evidence-backed absence in the literature: an untested condition, an unevaluated combination, a contradicted result. A good research question turns the gap into something you can answer with data.

## Core Rules and Concepts

1. Find gaps by tabulating what has been done (methods x datasets x conditions) and looking at empty cells.
2. A gap is not 'nobody did X'; it is 'X matters because Y, and existing work leaves Z unanswered'.
3. Use the FINER test: Feasible, Interesting, Novel, Ethical, Relevant.
4. Write research questions as measurable comparisons: 'Does A reduce B compared with C under D?'
5. Convert each question into a null and alternative hypothesis before designing experiments.

## Checklist

- [ ] My gap is backed by at least three cited papers
- [ ] The question names variables, a population/dataset and a metric
- [ ] I wrote H0 and H1
- [ ] I checked feasibility with my time and hardware
- [ ] A supervisor or peer reviewed the question

## Template / Syntax Reference

```text
Gap statement:
  "Prior work [1]-[3] evaluates <method> only on <condition>.
   It remains unclear whether <method> holds under <new condition>."

Research question:
  RQ1: Does <intervention> improve <metric> compared with <baseline> on <dataset>?
  H0: There is no difference in <metric>.
  H1: <intervention> yields higher <metric>.
```

## Python Helper: `research_helper.py`

Edit `STUDIED`, `METHODS` and `DATASETS` to match your own literature table, run the script, and pick the gap that is both empty and worth filling. Then test your draft question with `check_question()`.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `collections`

`collections` provides Counter and defaultdict for counting and grouping.

```python
from collections import defaultdict
grid = defaultdict(set)
grid["CNN"].add("MNIST")
print(dict(grid))  # {'CNN': {'MNIST'}}
```

## Practice Exercises

1. Build a 4x4 coverage grid for your topic and list the empty cells.
2. Write three research questions for one gap and rank them with FINER.
3. Write H0 and H1 for your best question.

## Navigation

- Previous: Day 01 - Nature of Scientific Inquiry, Engineering Research vs. Review Papers
- Next: Day 03 - Academic Search Strategies — Boolean Queries, Google Scholar, IEEE Xplore & arXiv

> Revision note (2025-11-02, pass 1): clarified wording and examples.

> Revision note (2025-11-02, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-02, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-02, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-02, pass 5): improved the structure of the examples.

> Revision note (2025-11-02, pass 6): re-read the day against the curriculum outline.

> Revision note (2025-11-02, pass 7): clarified wording and examples.
