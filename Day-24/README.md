# Day 24 - Understanding Peer Review — Single-Blind, Double-Blind & Open Review

**Date:** 2025-11-24  |  **Level:** Undergraduate / junior

## Overview

Peer review is expert evaluation of a manuscript before publication. Venues differ in how identities are handled, and decisions usually range from accept to reject after considering several reviewers' recommendations.

## Core Rules and Concepts

1. Single-blind: reviewers know the authors; authors do not know reviewers. Double-blind: neither knows the other. Open review: identities and sometimes reports are public.
2. Double-blind submissions must remove author names, self-identifying links and revealing self-citations (use 'prior work [3]').
3. Reviewers assess novelty, soundness, significance, clarity and reproducibility.
4. Typical decisions: accept, minor revision, major revision, reject.
5. Reviewer disagreement is normal; focus on addressing concrete, evidence-based comments.

## Checklist

- [ ] I know the review model of my target venue
- [ ] Anonymised the manuscript if required
- [ ] Checked acknowledgements and metadata for identity leaks
- [ ] Prepared to respond within the deadline
- [ ] Understand the decision categories

## Template / Syntax Reference

```text
Review form:
  Summary of the paper (3-4 sentences)
  Strengths: ...
  Weaknesses: ...
  Questions for authors: ...
  Scores (1-5): Novelty | Soundness | Clarity | Significance | Reproducibility
  Recommendation: Accept / Minor / Major / Reject
  Confidence (1-5): ...
```

## Python Helper: `research_helper.py`

Enter three imaginary reviews (or mock reviews of a classmate's paper), run the script and discuss whether the suggested decision matches your own judgement. Real editors weigh reviewer comments, not just averages.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `statistics`

`statistics` provides mean, median and standard deviation without extra packages.

```python
import statistics as st
print(st.mean([4, 3, 5]), st.stdev([4, 3, 5]))
```

## Practice Exercises

1. Write a mock review of a short paper using the review form.
2. Anonymise a manuscript title page.
3. List the advantages and disadvantages of open review.

## Navigation

- Previous: Day 23 - Open Science — Preprints, FAIR Data Principles & GitHub Artifact Badges
- Next: Day 25 - Writing Constructive Rebuttal Letters & Reviewer Response Matrices

> Revision note (2025-11-24, pass 1): clarified wording and examples.

> Revision note (2025-11-24, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-24, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-24, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-24, pass 5): improved the structure of the examples.
