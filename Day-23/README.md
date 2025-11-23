# Day 23 - Open Science — Preprints, FAIR Data Principles & GitHub Artifact Badges

**Date:** 2025-11-23  |  **Level:** Undergraduate / junior

## Overview

Open science makes research outputs transparent and reusable. Preprints share manuscripts early, FAIR principles guide data sharing (Findable, Accessible, Interoperable, Reusable) and repository badges signal artifact quality.

## Core Rules and Concepts

1. Preprints (arXiv, TechRxiv, OSF) are not peer reviewed; label them clearly and check the target journal's preprint policy.
2. Findable: persistent identifier (DOI) and rich metadata. Accessible: retrievable by a standard protocol.
3. Interoperable: open formats and shared vocabularies. Reusable: clear licence and provenance.
4. Archive code and data on a service that mints DOIs (for example Zenodo) rather than only a GitHub link.
5. Add a README, licence, citation file and environment file to every research repository.

## Checklist

- [ ] Repository has README and LICENSE
- [ ] CITATION.cff or citation instructions present
- [ ] Environment file lists dependencies
- [ ] Data stored in open formats
- [ ] DOI obtained for the archived release

## Template / Syntax Reference

```text
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Artifact: Available](https://img.shields.io/badge/Artifact-Available-brightgreen)
![Data: FAIR](https://img.shields.io/badge/Data-FAIR-blue)

Repository checklist: README.md | LICENSE | CITATION.cff | requirements.txt | data/ | results/
```

## Python Helper: `research_helper.py`

Run the script from the root folder of one of your repositories (`python path/to/research_helper.py`). Add the missing files, then paste the suggested badge Markdown at the top of your README. Remember badges must reflect true review or availability status.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

## Library Spotlight: `pathlib`

`pathlib` provides portable file-system paths.

```python
from pathlib import Path
print(Path("README.md").exists())
```

## Practice Exercises

1. Audit one of your repositories and add the missing files.
2. Upload a small dataset to a DOI-minting service and cite it.
3. Read the preprint policy of one journal.

## Navigation

- Previous: Day 22 - Bibliometric Indicators — Impact Factor, h-index, i10-index & CiteScore Calculator
- Next: Day 24 - Understanding Peer Review — Single-Blind, Double-Blind & Open Review

> Revision note (2025-11-23, pass 1): clarified wording and examples.

> Revision note (2025-11-23, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-23, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-23, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-23, pass 5): improved the structure of the examples.
