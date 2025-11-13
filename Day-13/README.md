# Day 13 - Academic Tone, Conciseness, Active vs. Passive Voice & Readability Metrics (Flesch-Kincaid)

**Date:** 2025-11-13  |  **Level:** Undergraduate / junior

## Overview

Clear scientific writing is precise, concise and objective. Readability formulas such as Flesch Reading Ease and Flesch-Kincaid Grade give a rough, automatic estimate of how hard a text is to read.

## Core Rules and Concepts

1. Prefer short, specific sentences; split sentences longer than about 30 words.
2. Use active voice when the actor matters ('We trained the model'); passive is acceptable for methods when the actor is irrelevant.
3. Delete filler such as 'it is worth noting that' and 'in order to'.
4. Avoid contractions, slang and unexplained abbreviations.
5. Flesch Reading Ease = 206.835 - 1.015(words/sentences) - 84.6(syllables/words); FK Grade = 0.39(words/sentences) + 11.8(syllables/words) - 15.59.

## Checklist

- [ ] Average sentence length under about 25 words
- [ ] Passive voice used deliberately
- [ ] No filler phrases
- [ ] Terms defined before use
- [ ] Readability score checked but not obeyed blindly

## Template / Syntax Reference

```text
Wordy: "In order to be able to make a determination of the accuracy, it was decided that..."
Better: "To measure accuracy, we ..."

Filler phrases to delete: it should be noted that | due to the fact that | in the event that
```

## Python Helper: `research_helper.py`

Run the script on a paragraph of your own writing. Aim for a lower grade level through shorter sentences, but keep technical terms that your audience needs.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `re`

`re` provides regular expressions for pattern matching and cleaning text.

```python
import re
print(len(re.findall(r"[.!?]+", "One. Two! Three?")))  # 3 sentences
```

## Practice Exercises

1. Cut 20% of the words from a paragraph without losing meaning.
2. Convert five passive sentences to active where appropriate.
3. Compare the scores of an abstract and a conclusion.

## Navigation

- Previous: Day 12 - Writing the Discussion, Limitations & Future Work Sections
- Next: Day 14 - Citation Styles — IEEE Numeric vs. APA Author-Date Rules

> Revision note (2025-11-13, pass 1): clarified wording and examples.

> Revision note (2025-11-13, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-13, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-13, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-13, pass 5): improved the structure of the examples.

> Revision note (2025-11-13, pass 6): re-read the day against the curriculum outline.
