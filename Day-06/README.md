# Day 06 - Literature Synthesis Matrices — Comparing Baselines, Datasets & Limitations

**Date:** 2025-11-06  |  **Level:** Undergraduate / junior

## Overview

A synthesis matrix puts papers in rows and comparison dimensions (method, dataset, metric, limitation) in columns. It turns a pile of summaries into an argument about what is known and what is missing.

## Core Rules and Concepts

1. Choose columns that serve your research question: method, dataset, metric, result, limitation.
2. Use the same units and metrics across rows, or note when they differ.
3. Write synthesis sentences that compare papers ('A and B agree on X, but differ on Y'), not paper-by-paper summaries.
4. Count patterns (most-used datasets, common limitations) to support gap claims.
5. Keep the matrix in CSV so it can be sorted and reused in LaTeX.

## Checklist

- [ ] Each paper has a citation key
- [ ] Columns are consistent
- [ ] Limitations are specific, not generic
- [ ] I counted datasets and methods
- [ ] I wrote at least three synthesis sentences

## Template / Syntax Reference

```text
| Key | Method | Dataset | Metric | Result | Limitation |
|-----|--------|---------|--------|--------|------------|
| smith2023 | CNN | CIFAR-10 | Acc | 91.2 | small data only |

Synthesis sentence:
  "[1] and [3] both rely on CIFAR-10, whereas only [2] evaluates on real-world images."
```

## Python Helper: `research_helper.py`

Add one dictionary per paper you read, run the script, copy the Markdown table into your notes and use the printed pattern counts to write synthesis sentences.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `csv`

`csv` provides reading and writing tabular results.

```python
import csv, sys
w = csv.writer(sys.stdout)
w.writerow(["key", "method"]); w.writerow(["a2023", "CNN"])
```

## Practice Exercises

1. Build a matrix with eight papers on your topic.
2. Write three synthesis sentences from the matrix.
3. Identify the most common limitation and propose a study to address it.

## Navigation

- Previous: Day 05 - Conducting a Systematic Literature Review & PRISMA Flow Diagrams
- Next: Day 07 - The IMRaD Structure — Introduction, Methods, Results & Discussion

> Revision note (2025-11-06, pass 1): clarified wording and examples.

> Revision note (2025-11-06, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-06, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-06, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-06, pass 5): improved the structure of the examples.
