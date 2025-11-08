# Day 08 - Crafting Informative Paper Titles, Keywords & Structured Abstracts

**Date:** 2025-11-08  |  **Level:** Undergraduate / junior

## Overview

The title, keywords and abstract are the parts most people read. A good title is specific and searchable, keywords add terms not already in the title, and a structured abstract states background, objective, method, results and conclusion.

## Core Rules and Concepts

1. Titles should name the problem, method and context in about 10-15 words; avoid vague words like 'study of'.
2. Choose 4-6 keywords; include synonyms and standard terms from your database search.
3. Abstracts typically run 150-250 words and contain concrete numbers from your results.
4. Do not cite references or define abbreviations unnecessarily in the abstract.
5. Write the abstract last, then check that every claim appears in the paper.

## Checklist

- [ ] Title includes the main method or topic
- [ ] Keywords are not just repeated title words
- [ ] Abstract has a numeric result
- [ ] Abstract length is within the venue limit
- [ ] Acronyms are expanded on first use

## Template / Syntax Reference

```text
Structured abstract:
  Background: <one sentence of context>
  Objective: <what you aimed to do>
  Methods: <approach and data>
  Results: <key numbers>
  Conclusion: <what it means>

Title formula: <Method> for <Problem> in <Context>: <Key Finding>
```

## Python Helper: `research_helper.py`

Replace `title` and `abstract` with your draft, then run the script. Use the keyword suggestions as a starting list and verify them against the terms used in your target journal.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `collections`

`collections` provides Counter and defaultdict for counting and grouping.

```python
from collections import Counter
print(Counter("edge latency edge".split()).most_common(1))
```

## Practice Exercises

1. Write three alternative titles for your project and pick one.
2. Convert an unstructured abstract into the five-part structure.
3. List six keywords and mark which ones are not in the title.

## Navigation

- Previous: Day 07 - The IMRaD Structure — Introduction, Methods, Results & Discussion
- Next: Day 09 - Writing a Compelling Introduction (CARS — Create a Research Space Model)

> Revision note (2025-11-08, pass 1): clarified wording and examples.

> Revision note (2025-11-08, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-08, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-08, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-08, pass 5): improved the structure of the examples.

> Revision note (2025-11-08, pass 6): re-read the day against the curriculum outline.

> Revision note (2025-11-08, pass 7): clarified wording and examples.
