# Day 19 - Scientific Data Visualization Principles — Colorblind Palettes & Chart Integrity

**Date:** 2025-11-19  |  **Level:** Undergraduate / junior

## Overview

Figures should show data honestly and be readable by everyone, including readers with colour vision deficiency and those who print in grayscale. You will use the Okabe-Ito palette and check colour contrast.

## Core Rules and Concepts

1. Choose the chart type for the question: line for trends, bar for comparisons, scatter for relationships.
2. Start bar-chart axes at zero; truncated axes exaggerate differences.
3. Label axes with units, add a legend only when needed and keep fonts readable at column width.
4. Use colourblind-safe palettes (Okabe-Ito) and vary line style or markers too.
5. Avoid 3D effects and dual axes unless essential; report uncertainty with error bars.

## Checklist

- [ ] Axes labelled with units
- [ ] Palette is colourblind-safe
- [ ] Figure readable in grayscale
- [ ] Error bars or intervals included
- [ ] Caption explains how to read the figure

## Template / Syntax Reference

```text
Okabe-Ito palette:
  black #000000 | orange #E69F00 | sky blue #56B4E9 | bluish green #009E73
  yellow #F0E442 | blue #0072B2 | vermillion #D55E00 | reddish purple #CC79A7

Caption pattern: "Figure 2. Latency (ms) versus load for three schedulers; error bars show 95% CI."
```

## Python Helper: `research_helper.py`

Run the script to see which palette colours have enough contrast on white. Use the hex codes in your plotting library and combine colour with different markers or line styles so grayscale printouts remain readable.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `statistics`

`statistics` provides mean, median and standard deviation without extra packages.

```python
import statistics as st
print(st.median([3, 1, 4, 1, 5]))
```

## Practice Exercises

1. Redraw a rainbow-coloured chart with the Okabe-Ito palette.
2. Print a figure in grayscale and check if series are distinguishable.
3. Rewrite a caption so it explains what the reader should notice.

## Navigation

- Previous: Day 18 - Python-to-LaTeX Results Table Generator Script (`csv` to `.tex`)
- Next: Day 20 - Research Ethics, Plagiarism, Self-Plagiarism & Similarity Detection (`difflib`)

> Revision note (2025-11-19, pass 1): clarified wording and examples.

> Revision note (2025-11-19, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-19, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-19, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-19, pass 5): improved the structure of the examples.
