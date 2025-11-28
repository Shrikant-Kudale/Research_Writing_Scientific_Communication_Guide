# Day 28 - Writing Grant Proposals, Problem Statements & Project Budgets

**Date:** 2025-11-28  |  **Level:** Undergraduate / junior

## Overview

Grant proposals persuade funders that a problem matters, your plan is feasible and your budget is reasonable. Core elements are a problem statement, objectives, methodology, timeline, expected outcomes and a justified budget.

## Core Rules and Concepts

1. Open with a problem statement: who is affected, what is the gap, and why now, supported by evidence.
2. Write SMART objectives (Specific, Measurable, Achievable, Relevant, Time-bound).
3. Connect activities to deliverables and milestones on a timeline.
4. Justify every budget line (equipment, personnel, travel, publication fees) and add indirect costs only as the funder allows.
5. Follow the funder's template and page limits exactly; write for a non-specialist reviewer.

## Checklist

- [ ] Problem statement cites evidence
- [ ] Objectives are measurable
- [ ] Timeline has milestones
- [ ] Budget lines are justified
- [ ] Risks and mitigation described

## Template / Syntax Reference

```text
Problem statement:
  <Population> faces <problem>, causing <impact> (evidence [1]). Existing solutions <limitation>.
Objective 1: By month 6, develop <deliverable> achieving <metric>.
Budget justification: Laptop GPU workstation (USD 2,400) is needed to train models in Objective 2.
```

## Python Helper: `research_helper.py`

Replace `BUDGET_CSV` with your own budget lines and set `INDIRECT_RATE` to what the funder allows. Use the category totals in your budget table and write one justification sentence for each line.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `csv`

`csv` provides reading and writing tabular results.

```python
import csv, io
print(list(csv.reader(io.StringIO("item,cost\nGPU,2400"))))
```

## Practice Exercises

1. Write a 100-word problem statement with a citation.
2. Turn two vague aims into SMART objectives.
3. Create a six-line budget with a justification for each line.

## Navigation

- Previous: Day 27 - Delivering a 10-Minute Conference Presentation & Handling Q&A
- Next: Day 29 - Technical Documentation — Writing Clear READMEs, RFCs & Architecture Decision Records

> Revision note (2025-11-28, pass 1): clarified wording and examples.

> Revision note (2025-11-28, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-28, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-28, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-28, pass 5): improved the structure of the examples.

> Revision note (2025-11-28, pass 6): re-read the day against the curriculum outline.
