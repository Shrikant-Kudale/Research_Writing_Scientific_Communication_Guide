# Day 30 - Capstone — Complete IEEE Conference Paper Template, BibTeX & Readability Checker

**Date:** 2025-11-30  |  **Level:** Undergraduate / junior

## Overview

The capstone combines the month: a complete IEEE conference paper template with BibTeX references, plus a pre-submission checker that reviews structure, length, citations and readability of your draft.

## Core Rules and Concepts

1. Follow the venue's page limit and template exactly; do not alter margins or font sizes.
2. Check structure (IMRaD), numbered citations, figure and table references and consistent terminology.
3. Run the readability and style checker, then read the paper aloud once.
4. Validate the `.bib` file and confirm every citation key resolves.
5. Submit a PDF that passes the venue's format check and keep source files with the version tag.

## Checklist

- [ ] Paper compiles cleanly
- [ ] All citations resolve
- [ ] Abstract within word limit
- [ ] Readability checked
- [ ] Anonymised if double-blind
- [ ] Code and data links included

## Template / Syntax Reference

```latex
\documentclass[conference]{IEEEtran}
\begin{document}
% See paper_template.tex in this folder for the complete starter.
\end{document}
```

## Python Helper: `research_helper.py`

Convert your draft to plain text, paste it into `draft` (or read it from a file) and fix each reported item. Then compile `paper_template.tex` with `references.bib`, run the checks one last time and submit.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

Additional files in this folder: `paper_template.tex`, `references.bib`.

## Library Spotlight: `difflib`

`difflib` provides comparing texts and measuring similarity.

```python
import difflib
print(difflib.get_close_matches("Resutls", ["Results", "Methods"]))
```

## Practice Exercises

1. Fill the template with your own mini-paper.
2. Run the checker on your draft and fix every issue.
3. Swap drafts with a classmate and write a mock review.

## Navigation

- Previous: Day 29 - Technical Documentation — Writing Clear READMEs, RFCs & Architecture Decision Records
- Next: (end of the guide - revise and submit!)

> Revision note (2025-11-30, pass 1): clarified wording and examples.

> Revision note (2025-11-30, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-30, pass 3): added a usage reminder for the helper script.
