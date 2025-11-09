# Day 09 - Writing a Compelling Introduction (CARS — Create a Research Space Model)

**Date:** 2025-11-09  |  **Level:** Undergraduate / junior

## Overview

John Swales' CARS model describes three moves of a strong introduction: establish a territory, establish a niche (the gap) and occupy the niche (your contribution).

## Core Rules and Concepts

1. Move 1: Establish a territory by showing the topic matters and summarising prior work.
2. Move 2: Establish a niche by indicating a gap, a question or a contradiction.
3. Move 3: Occupy the niche by stating purpose, main findings and paper outline.
4. Use signal phrases such as 'However, ...' and 'To address this gap, ...' to mark the moves.
5. State contributions as a short numbered list when you have more than one.

## Checklist

- [ ] The first sentence is concrete, not a cliche
- [ ] The gap is supported by citations
- [ ] Contributions are explicit
- [ ] The roadmap paragraph matches the actual sections
- [ ] No results are over-claimed

## Template / Syntax Reference

```text
Move 1: <Topic> is important because <reason> [1]. Recent work has <summary> [2]-[4].
Move 2: However, <limitation or open question>. It remains unclear <gap>.
Move 3: This paper <purpose>. Our main contributions are: (1) ..., (2) ..., (3) ...
        The rest of the paper is organised as follows. Section 2 ...
```

## Python Helper: `research_helper.py`

Paste your introduction into `intro`. If Move 2 or Move 3 is missing, add a gap sentence or a clear contribution statement and run again.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `re`

`re` provides regular expressions for pattern matching and cleaning text.

```python
import re
s = "However, existing work ignores energy."
print(bool(re.match(r"^However", s)))
```

## Practice Exercises

1. Highlight the three moves in the introduction of a paper you admire.
2. Rewrite a weak introduction so Move 2 is explicit.
3. Write a numbered contribution list of three items.

## Navigation

- Previous: Day 08 - Crafting Informative Paper Titles, Keywords & Structured Abstracts
- Next: Day 10 - Writing the Methodology Section for Experimental Reproducibility

> Revision note (2025-11-09, pass 1): clarified wording and examples.

> Revision note (2025-11-09, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-09, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-09, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-09, pass 5): improved the structure of the examples.

> Revision note (2025-11-09, pass 6): re-read the day against the curriculum outline.

> Revision note (2025-11-09, pass 7): clarified wording and examples.
