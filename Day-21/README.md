# Day 21 - Authorship Criteria (CRediT Taxonomy), Conflicts of Interest & AI Disclosure

**Date:** 2025-11-21  |  **Level:** Undergraduate / junior

## Overview

Authorship carries credit and accountability. The CRediT taxonomy lists 14 contributor roles so contributions are transparent. You should also disclose conflicts of interest and any use of generative AI tools according to the venue's policy.

## Core Rules and Concepts

1. Authors make substantial contributions, approve the final version and agree to be accountable for the work (ICMJE-style criteria).
2. Use the 14 CRediT roles to describe who did what: Conceptualization, Data curation, Formal analysis, Funding acquisition, Investigation, Methodology, Project administration, Resources, Software, Supervision, Validation, Visualization, Writing - original draft, Writing - review & editing.
3. Declare financial or personal relationships that could be seen as influencing the work.
4. Acknowledge helpers who do not meet authorship criteria in the Acknowledgements.
5. Disclose AI tools used (name, version, purpose); AI tools cannot be authors and authors remain responsible for all content.

## Checklist

- [ ] Author order agreed in writing
- [ ] CRediT roles assigned
- [ ] Conflict-of-interest statement written
- [ ] Funding acknowledged
- [ ] AI-use statement included if required

## Template / Syntax Reference

```text
Author contributions (CRediT): A.S.: Conceptualization, Software, Writing - original draft.
B.K.: Supervision, Writing - review & editing.

Competing interests: The authors declare no competing interests.

AI disclosure: A generative AI assistant was used to improve grammar in Section 2.
The authors reviewed and take full responsibility for the content.
```

## Python Helper: `research_helper.py`

Edit the `team` dictionary, run the script and fix any reported problem (the sample deliberately contains a misspelt role). Paste the generated statements into your manuscript if the venue asks for them.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `json`

`json` provides storing configuration and logs in a portable format.

```python
import json
print(json.dumps({"A.S.": ["Software"]}))
```

## Practice Exercises

1. Assign CRediT roles for a group project.
2. Write a conflict-of-interest statement for a fictional study.
3. Find the AI policy of a journal in your field and summarise it.

## Navigation

- Previous: Day 20 - Research Ethics, Plagiarism, Self-Plagiarism & Similarity Detection (`difflib`)
- Next: Day 22 - Bibliometric Indicators — Impact Factor, h-index, i10-index & CiteScore Calculator

> Revision note (2025-11-21, pass 1): clarified wording and examples.

> Revision note (2025-11-21, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-21, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-21, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-21, pass 5): improved the structure of the examples.
