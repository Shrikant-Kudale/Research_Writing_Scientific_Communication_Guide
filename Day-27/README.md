# Day 27 - Delivering a 10-Minute Conference Presentation & Handling Q&A

**Date:** 2025-11-27  |  **Level:** Undergraduate / junior

## Overview

A short talk has one message, a clear story and tight timing. Plan about one slide per minute, practise aloud, and prepare for questions by anticipating them and answering honestly and briefly.

## Core Rules and Concepts

1. Structure: problem (2 min), approach (3 min), results (3 min), conclusion and next steps (2 min).
2. One idea per slide; use figures and a few words, not paragraphs.
3. Rehearse aloud at least three times with a timer; cut content rather than speaking faster.
4. In Q&A: listen fully, repeat or rephrase the question, answer concisely, and say 'I don't know, but I would test it by...' when needed.
5. Prepare backup slides for expected questions (limitations, baselines, data).

## Checklist

- [ ] Talk fits the time slot with buffer
- [ ] Opening states the problem in one sentence
- [ ] Every slide has a purpose
- [ ] Backup slides prepared
- [ ] Practised answers to five likely questions

## Template / Syntax Reference

```text
Timing plan (10 min):
  0:00 Hook + problem          (1 slide)
  1:30 Gap and contribution    (1 slide)
  3:00 Method overview         (2 slides)
  5:30 Results                 (3 slides)
  8:30 Conclusion + future     (1 slide)
  9:30 Thank you + contact     (buffer)
```

## Python Helper: `research_helper.py`

Adjust `PLAN` to your slides, rehearse, and add the measured times to `analyse_rehearsals()`. If the mean exceeds the target minus a buffer, remove content.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `statistics`

`statistics` provides mean, median and standard deviation without extra packages.

```python
import statistics as st
print(st.mean([9.5, 10.2, 9.8]))
```

## Practice Exercises

1. Record yourself giving a 5-minute talk and note filler words.
2. Write answers to the five likely questions.
3. Cut your slide count by 25% and rehearse again.

## Navigation

- Previous: Day 26 - Designing High-Impact Conference Posters (Layout, Typography & Visual Hierarchy)
- Next: Day 28 - Writing Grant Proposals, Problem Statements & Project Budgets

> Revision note (2025-11-27, pass 1): clarified wording and examples.

> Revision note (2025-11-27, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-27, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-27, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-27, pass 5): improved the structure of the examples.

> Revision note (2025-11-27, pass 6): re-read the day against the curriculum outline.
