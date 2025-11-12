# Day 12 - Writing the Discussion, Limitations & Future Work Sections

**Date:** 2025-11-12  |  **Level:** Undergraduate / junior

## Overview

The Discussion explains what your results mean. It restates the main finding, compares it with prior work, acknowledges limitations honestly and proposes next steps.

## Core Rules and Concepts

1. Start with the main finding that answers the research question.
2. Compare your numbers with prior work and explain agreements and differences.
3. Use hedging verbs ('suggests', 'indicates') unless the evidence is conclusive.
4. State limitations specifically: sample size, dataset bias, simplified assumptions.
5. End with concrete future work and implications, not a vague 'more research is needed'.

## Checklist

- [ ] The first paragraph answers the RQ
- [ ] At least two comparisons with prior work
- [ ] Limitations are specific
- [ ] No new results introduced
- [ ] Future work is actionable

## Template / Syntax Reference

```text
Paragraph 1: Our results show <main finding>, answering RQ1.
Paragraph 2: This agrees with [4] but differs from [7], possibly because <reason>.
Paragraph 3: Limitations. First, <limit>. Second, <limit>. These may affect <claim>.
Paragraph 4: Future work should <specific next step>.
```

## Python Helper: `research_helper.py`

Paste your Discussion into `sample`, run the script and revise each flagged sentence. The tool is a rough guide, so judge every flag in context.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `re`

`re` provides regular expressions for pattern matching and cleaning text.

```python
import re
print(re.findall(r"\b(always|never|prove)\b", "This proves it always works"))
```

## Practice Exercises

1. Rewrite three overclaims into hedged statements.
2. List four limitations of a past project.
3. Write a future-work paragraph with two concrete next experiments.

## Navigation

- Previous: Day 11 - Presenting Results Objectively — Tables, Error Bars & Statistical Significance
- Next: Day 13 - Academic Tone, Conciseness, Active vs. Passive Voice & Readability Metrics (Flesch-Kincaid)

> Revision note (2025-11-12, pass 1): clarified wording and examples.

> Revision note (2025-11-12, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-12, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-12, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-12, pass 5): improved the structure of the examples.
