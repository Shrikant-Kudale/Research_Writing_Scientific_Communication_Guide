# Day 07 - The IMRaD Structure — Introduction, Methods, Results & Discussion

**Date:** 2025-11-07  |  **Level:** Undergraduate / junior

## Overview

IMRaD answers four questions: Why did you do it (Introduction)? How (Methods)? What did you find (Results)? What does it mean (Discussion)? Most scientific and engineering papers follow this hourglass structure.

## Core Rules and Concepts

1. Introduction: broad context, gap, objective and contribution.
2. Methods: enough detail for another researcher to repeat the work.
3. Results: facts only, with tables and figures, without interpretation.
4. Discussion: interpret results, compare with prior work, state limitations and implications.
5. Keep each section's job separate; do not put new results in the Discussion.

## Checklist

- [ ] Sections appear in IMRaD order
- [ ] Results contain no speculation
- [ ] Discussion answers the research question
- [ ] Every figure is referenced in the text
- [ ] Abstract mirrors the IMRaD structure

## Template / Syntax Reference

```text
Abstract
1 Introduction      (context -> gap -> objective -> contribution)
2 Methods           (materials, setup, procedure, analysis)
3 Results           (tables, figures, statistics)
4 Discussion        (interpretation, comparison, limitations, future work)
5 Conclusion
References
```

## Python Helper: `research_helper.py`

Paste a plain-text draft with headings such as `1 Introduction` into `draft`, run the script and fix any missing, misordered or oversized section.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `re`

`re` provides regular expressions for pattern matching and cleaning text.

```python
import re
text = "1 Introduction\n2 Methods"
print(re.findall(r"^\d+\s+(\w+)", text, re.M))
```

## Practice Exercises

1. Label every paragraph of a published paper with its IMRaD section.
2. Move any interpretation out of your Results section.
3. Draft a one-sentence purpose statement for each IMRaD section of your project.

## Navigation

- Previous: Day 06 - Literature Synthesis Matrices — Comparing Baselines, Datasets & Limitations
- Next: Day 08 - Crafting Informative Paper Titles, Keywords & Structured Abstracts

> Revision note (2025-11-07, pass 1): clarified wording and examples.

> Revision note (2025-11-07, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-07, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-07, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-07, pass 5): improved the structure of the examples.
