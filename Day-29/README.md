# Day 29 - Technical Documentation — Writing Clear READMEs, RFCs & Architecture Decision Records

**Date:** 2025-11-29  |  **Level:** Undergraduate / junior

## Overview

Clear documentation makes your research and code usable by others. A good README explains what the project does and how to run it; RFCs propose changes for discussion; Architecture Decision Records (ADRs) capture why a decision was made.

## Core Rules and Concepts

1. README essentials: title, one-paragraph purpose, installation, usage example, project structure, licence and citation.
2. Write for a reader who has never seen the project; put the quick-start near the top.
3. RFC: problem, proposal, alternatives, risks and open questions; collect feedback before implementing.
4. ADR: title, status, context, decision, consequences; keep one ADR per decision and number them.
5. Keep docs next to the code, in version control, and update them in the same commit as the change.

## Checklist

- [ ] README has install and usage sections
- [ ] Licence file present
- [ ] Decisions recorded in ADRs
- [ ] Examples can be copied and run
- [ ] Docs updated with code changes

## Template / Syntax Reference

```markdown
# ADR 0003: Use CSV for experiment results
Status: Accepted (2025-11-29)
Context: Results must be easy to load in Python, R and LaTeX.
Decision: Store each run as one CSV row with a fixed header.
Consequences: Simple tooling; nested data needs a separate JSON file.
```

## Python Helper: `research_helper.py`

Paste the text of one of your READMEs into `readme` to see which sections are missing. Use `make_adr()` and save the output as `docs/adr/0001-title.md` whenever you make a notable technical decision.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `re`

`re` provides regular expressions for pattern matching and cleaning text.

```python
import re
print(re.findall(r"^#+\s+(.*)$", "# Title\n## Usage", re.M))
```

## Practice Exercises

1. Improve a README using the lint results.
2. Write one ADR for a decision in your project.
3. Ask a classmate to run your quick-start and record where they got stuck.

## Navigation

- Previous: Day 28 - Writing Grant Proposals, Problem Statements & Project Budgets
- Next: Day 30 - Capstone — Complete IEEE Conference Paper Template, BibTeX & Readability Checker

> Revision note (2025-11-29, pass 1): clarified wording and examples.

> Revision note (2025-11-29, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-29, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-29, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-29, pass 5): improved the structure of the examples.

> Revision note (2025-11-29, pass 6): re-read the day against the curriculum outline.

> Revision note (2025-11-29, pass 7): clarified wording and examples.
