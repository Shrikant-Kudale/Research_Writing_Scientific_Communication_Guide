# Day 26 - Designing High-Impact Conference Posters (Layout, Typography & Visual Hierarchy)

**Date:** 2025-11-26  |  **Level:** Undergraduate / junior

## Overview

A poster must communicate your main message in about a minute from a few metres away. Strong posters use a clear reading path, large type, generous white space and figures instead of paragraphs.

## Core Rules and Concepts

1. Lead with a title that states the finding or problem, readable from 2-3 metres (about 72 pt or larger).
2. Use a clear flow: columns or rows that follow Introduction, Methods, Results, Conclusion.
3. Keep text to roughly 300-800 words in total; prefer figures, short bullets and captions.
4. Body text at least 24 pt, section headings 36 pt or larger; use at most two typefaces.
5. Include a QR code to the paper or repository and your contact details.

## Checklist

- [ ] Main message visible from 3 m
- [ ] Word count within budget
- [ ] Figures have large labels
- [ ] Consistent colour palette
- [ ] QR code and contact included

## Template / Syntax Reference

```text
Poster layout (A0 landscape, 3 columns)
| Title banner + authors + logos                  |
| Introduction/Gap | Methods       | Results (figs) |
| Research Q       | Diagram       | Key table      |
| Contribution     |               | Conclusion + QR|
```

## Python Helper: `research_helper.py`

Describe your draft poster in the `spec` dictionary, run the script and fix every flagged item. Then print a draft at 25% size and stand two metres away to check readability.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `json`

`json` provides storing configuration and logs in a portable format.

```python
import json
spec = {"title_pt": 80, "body_pt": 28}
print(json.dumps(spec))
```

## Practice Exercises

1. Sketch a poster layout for your project on paper.
2. Cut the text of a draft poster by 30%.
3. Present the poster to a friend in 90 seconds.

## Navigation

- Previous: Day 25 - Writing Constructive Rebuttal Letters & Reviewer Response Matrices
- Next: Day 27 - Delivering a 10-Minute Conference Presentation & Handling Q&A

> Revision note (2025-11-26, pass 1): clarified wording and examples.

> Revision note (2025-11-26, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-26, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-26, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-26, pass 5): improved the structure of the examples.

> Revision note (2025-11-26, pass 6): re-read the day against the curriculum outline.

> Revision note (2025-11-26, pass 7): clarified wording and examples.
