# Day 11 - Presenting Results Objectively — Tables, Error Bars & Statistical Significance

**Date:** 2025-11-11  |  **Level:** Undergraduate / junior

## Overview

The Results section reports what you found without interpretation. You will learn to summarise repeated measurements with mean, standard deviation and confidence intervals and to describe differences with an appropriate statistical test.

## Core Rules and Concepts

1. Report the number of repetitions (n) and the spread (standard deviation or confidence interval), not just the mean.
2. State what error bars represent in every figure caption (SD, SEM or 95% CI).
3. Report the exact test, test statistic and p-value or effect size; avoid 'significant' without a test.
4. Statistical significance is not practical importance; also report effect size.
5. Present each result once: either in a table or in text, with the table carrying the full numbers.

## Checklist

- [ ] n is stated for every result
- [ ] Error bars explained in captions
- [ ] Baselines included in the same table
- [ ] Units and decimal places are consistent
- [ ] No interpretation language in Results

## Template / Syntax Reference

```text
Table caption: "Mean accuracy (%) +/- standard deviation over 10 runs."
Text pattern: "Method A achieved higher accuracy than Method B (91.2 +/- 0.8 vs. 89.5 +/- 1.1;
               Welch's t-test, t = 3.9, p < 0.01)."
```

## Python Helper: `research_helper.py`

Replace the two lists with your repeated measurements. The script prints table-ready summaries and a Welch t statistic you can compare with the critical value, but always confirm with a statistics package for the exact p-value.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `statistics`

`statistics` provides mean, median and standard deviation without extra packages.

```python
import statistics as st
runs = [90.1, 91.0, 92.2]
print(round(st.mean(runs), 2), round(st.stdev(runs), 2))
```

## Practice Exercises

1. Summarise ten runs of an experiment as mean +/- SD.
2. Write a figure caption that explains the error bars.
3. Rewrite a Results paragraph to remove interpretation.

## Navigation

- Previous: Day 10 - Writing the Methodology Section for Experimental Reproducibility
- Next: Day 12 - Writing the Discussion, Limitations & Future Work Sections

> Revision note (2025-11-11, pass 1): clarified wording and examples.

> Revision note (2025-11-11, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-11, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-11, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-11, pass 5): improved the structure of the examples.

> Revision note (2025-11-11, pass 6): re-read the day against the curriculum outline.

> Revision note (2025-11-11, pass 7): clarified wording and examples.
