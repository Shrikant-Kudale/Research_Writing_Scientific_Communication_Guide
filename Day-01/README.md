# Day 01 - Nature of Scientific Inquiry, Engineering Research vs. Review Papers

**Date:** 2025-11-01  |  **Level:** Undergraduate / junior

## Overview

Scientific inquiry is a cycle of observing, hypothesising, testing and revising. Today you learn how an original engineering research paper (new method, experiment, evidence) differs from a review paper (organised synthesis of existing work), so you pick the right genre for your goal.

## Core Rules and Concepts

1. Original research papers report new data, methods or analysis; review papers organise and critique published work.
2. A claim is scientific only if it is testable and could be shown wrong by evidence (falsifiability).
3. Engineering papers usually add a design contribution: a system, algorithm or prototype plus an evaluation.
4. Review papers need an explicit scope, search method and organising framework (taxonomy, timeline or matrix).
5. Always state the contribution type in the introduction so readers know what to expect.

## Checklist

- [ ] I can state my paper's contribution in one sentence
- [ ] I know whether my work is original research, a review, or a short communication
- [ ] My claims are testable
- [ ] I identified the target venue type (journal, conference, workshop)
- [ ] I wrote down the evidence each claim needs

## Template / Syntax Reference

```text
Contribution statement template:
  "This paper proposes <method/system> to address <problem>.
   We evaluate it on <dataset/testbed> and show <measurable outcome>."

Review scope template:
  "This review covers <topic> published between <year> and <year>,
   searched in <databases>, organised by <taxonomy>."
```

## Python Helper: `research_helper.py`

Run `python research_helper.py` to classify the two built-in abstracts, then paste your own abstract into `classify()`. Compare the verdict with your own judgement and explain any disagreement.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `re`

`re` provides regular expressions for pattern matching and cleaning text.

```python
import re
abstract = "We propose a filter and evaluate it on 3 datasets."
print(bool(re.search(r"\bwe (propose|evaluate)\b", abstract.lower())))  # True
```

## Practice Exercises

1. Classify five abstracts from your field as research or review and justify each choice.
2. Rewrite one vague claim from a paper into a falsifiable claim.
3. Write a one-sentence contribution statement for a project you have done.

## Navigation

- Previous: (start of the guide)
- Next: Day 02 - Identifying a Research Gap & Formulating Testable Research Questions

> Revision note (2025-11-01, pass 1): clarified wording and examples.

> Revision note (2025-11-01, pass 2): tightened the checklist and exercises.
