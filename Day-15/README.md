# Day 15 - Managing References with BibTeX & Automated `.bib` Validator in Python

**Date:** 2025-11-15  |  **Level:** Undergraduate / junior

## Overview

BibTeX stores references in a `.bib` database so LaTeX can format them automatically. A small validator can catch missing fields and duplicate keys before submission.

## Core Rules and Concepts

1. Use consistent citation keys, for example `smith2023edge` (surname + year + keyword).
2. Each entry type has required fields: `article` needs author, title, journal, year; `inproceedings` needs author, title, booktitle, year.
3. Protect capitalisation of acronyms with braces: `{IEEE}`, `{CNN}`.
4. Include DOI or URL where available.
5. Keep one `.bib` file per project and remove duplicates.

## Checklist

- [ ] No duplicate keys
- [ ] All required fields present
- [ ] Braces protect acronyms
- [ ] DOIs added
- [ ] bibliography compiles without warnings

## Template / Syntax Reference

```bibtex
@article{smith2023edge,
  author  = {Smith, John and Lee, Ana},
  title   = {Edge caching for video streaming},
  journal = {{IEEE} Transactions on Networking},
  year    = {2023},
  volume  = {12},
  number  = {3},
  pages   = {100--110},
  doi     = {10.0000/example}
}
```

## Python Helper: `research_helper.py`

To check your own file, replace `sample` with `open('references.bib', encoding='utf-8').read()`. The parser expects one field per line, so reformat multi-line fields first.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

Additional files in this folder: `references.bib`.

## Library Spotlight: `re`

`re` provides regular expressions for pattern matching and cleaning text.

```python
import re
print(re.findall(r"@(\w+)\{([^,]+),", "@article{smith2023,"))
```

## Practice Exercises

1. Build a .bib file with ten entries and validate it.
2. Fix capitalisation problems using braces.
3. Extend the validator to flag missing page numbers.

## Navigation

- Previous: Day 14 - Citation Styles — IEEE Numeric vs. APA Author-Date Rules
- Next: Day 16 - Introduction to LaTeX for Scientific Papers (`article`, `IEEEtran` & Sections)

> Revision note (2025-11-15, pass 1): clarified wording and examples.

> Revision note (2025-11-15, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-15, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-15, pass 4): proofread the guide and fixed small typos.
