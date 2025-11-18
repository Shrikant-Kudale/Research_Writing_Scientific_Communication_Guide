# Day 18 - Python-to-LaTeX Results Table Generator Script (`csv` to `.tex`)

**Date:** 2025-11-18  |  **Level:** Undergraduate / junior

## Overview

Copy-pasting numbers into LaTeX invites errors. A short Python script can read experiment results from CSV, escape special characters, bold the best value in each column and output a booktabs table.

## Core Rules and Concepts

1. Keep the CSV as the single source of truth and regenerate the table whenever results change.
2. Escape LaTeX special characters (`&`, `%`, `_`, `#`) in text cells.
3. Use consistent decimal places and units across a column.
4. Bold the best value per metric and say whether higher or lower is better in the caption.
5. Include the generated `.tex` with `\input{}` so the paper always uses the latest table.

## Checklist

- [ ] CSV has a header row
- [ ] Special characters escaped
- [ ] Best values highlighted
- [ ] Caption states metric direction
- [ ] Table included via `\input`

## Template / Syntax Reference

```python
import csv
with open("results.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.reader(f))
header, body = rows[0], rows[1:]
```

## Python Helper: `research_helper.py`

Swap `CSV_TEXT` with the contents of your results file, for example `open('results.csv', encoding='utf-8').read()`, list lower-is-better columns in `LOWER_IS_BETTER`, and save the output as `results_table.tex`.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `csv`

`csv` provides reading and writing tabular results.

```python
import csv, io
for row in csv.reader(io.StringIO("a,b\n1,2")):
    print(row)
```

## Practice Exercises

1. Generate a table from your own CSV.
2. Add support for a `Std` column printed as `mean $\pm$ std`.
3. Write the `\input{}` line for your paper.

## Navigation

- Previous: Day 17 - Typesetting Mathematical Equations, Algorithms & Tables in LaTeX (`booktabs`)
- Next: Day 19 - Scientific Data Visualization Principles — Colorblind Palettes & Chart Integrity

> Revision note (2025-11-18, pass 1): clarified wording and examples.

> Revision note (2025-11-18, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-18, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-18, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-18, pass 5): improved the structure of the examples.
