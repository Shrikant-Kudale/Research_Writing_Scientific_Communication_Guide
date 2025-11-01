# Research-Writing-Scientific-Communication-Guide

A 30-day, undergraduate-level guide to academic research, technical writing and scientific communication
(1 November 2025 - 30 November 2025). Each day has a guide, a small Python or LaTeX/BibTeX helper and metadata.

## What is inside

- `Day-01/` ... `Day-30/`: `README.md` (rules, checklists, templates, exercises), `research_helper.py`
  (35-80 lines, standard library only) and `metadata.json`; some days add `.tex` / `.bib` templates.
- `repo_metadata.json`: overview of the whole schedule.
- `backdate_commit_pipeline.py`: interactive script that builds a day-by-day Git history for this study schedule.

## How to use

1. Read one day's `README.md`, then open `research_helper.py` and read the comments.
2. Run the helper yourself (`python research_helper.py`) and change the sample data to match your own work.
3. Complete the exercises and keep notes in your own repository.

## Curriculum

| Day | Date | Topic |
|-----|------|-------|
| 01 | 2025-11-01 | [Nature of Scientific Inquiry, Engineering Research vs. Review Papers](Day-01/README.md) |
| 02 | 2025-11-02 | [Identifying a Research Gap & Formulating Testable Research Questions](Day-02/README.md) |
| 03 | 2025-11-03 | [Academic Search Strategies — Boolean Queries, Google Scholar, IEEE Xplore & arXiv](Day-03/README.md) |
| 04 | 2025-11-04 | [How to Read a Research Paper Efficiently (Keshav's Three-Pass Method)](Day-04/README.md) |
| 05 | 2025-11-05 | [Conducting a Systematic Literature Review & PRISMA Flow Diagrams](Day-05/README.md) |
| 06 | 2025-11-06 | [Literature Synthesis Matrices — Comparing Baselines, Datasets & Limitations](Day-06/README.md) |
| 07 | 2025-11-07 | [The IMRaD Structure — Introduction, Methods, Results & Discussion](Day-07/README.md) |
| 08 | 2025-11-08 | [Crafting Informative Paper Titles, Keywords & Structured Abstracts](Day-08/README.md) |
| 09 | 2025-11-09 | [Writing a Compelling Introduction (CARS — Create a Research Space Model)](Day-09/README.md) |
| 10 | 2025-11-10 | [Writing the Methodology Section for Experimental Reproducibility](Day-10/README.md) |
| 11 | 2025-11-11 | [Presenting Results Objectively — Tables, Error Bars & Statistical Significance](Day-11/README.md) |
| 12 | 2025-11-12 | [Writing the Discussion, Limitations & Future Work Sections](Day-12/README.md) |
| 13 | 2025-11-13 | [Academic Tone, Conciseness, Active vs. Passive Voice & Readability Metrics (Flesch-Kincaid)](Day-13/README.md) |
| 14 | 2025-11-14 | [Citation Styles — IEEE Numeric vs. APA Author-Date Rules](Day-14/README.md) |
| 15 | 2025-11-15 | [Managing References with BibTeX & Automated `.bib` Validator in Python](Day-15/README.md) |
| 16 | 2025-11-16 | [Introduction to LaTeX for Scientific Papers (`article`, `IEEEtran` & Sections)](Day-16/README.md) |
| 17 | 2025-11-17 | [Typesetting Mathematical Equations, Algorithms & Tables in LaTeX (`booktabs`)](Day-17/README.md) |
| 18 | 2025-11-18 | [Python-to-LaTeX Results Table Generator Script (`csv` to `.tex`)](Day-18/README.md) |
| 19 | 2025-11-19 | [Scientific Data Visualization Principles — Colorblind Palettes & Chart Integrity](Day-19/README.md) |
| 20 | 2025-11-20 | [Research Ethics, Plagiarism, Self-Plagiarism & Similarity Detection (`difflib`)](Day-20/README.md) |
| 21 | 2025-11-21 | [Authorship Criteria (CRediT Taxonomy), Conflicts of Interest & AI Disclosure](Day-21/README.md) |
| 22 | 2025-11-22 | [Bibliometric Indicators — Impact Factor, h-index, i10-index & CiteScore Calculator](Day-22/README.md) |
| 23 | 2025-11-23 | [Open Science — Preprints, FAIR Data Principles & GitHub Artifact Badges](Day-23/README.md) |
| 24 | 2025-11-24 | [Understanding Peer Review — Single-Blind, Double-Blind & Open Review](Day-24/README.md) |
| 25 | 2025-11-25 | [Writing Constructive Rebuttal Letters & Reviewer Response Matrices](Day-25/README.md) |
| 26 | 2025-11-26 | [Designing High-Impact Conference Posters (Layout, Typography & Visual Hierarchy)](Day-26/README.md) |
| 27 | 2025-11-27 | [Delivering a 10-Minute Conference Presentation & Handling Q&A](Day-27/README.md) |
| 28 | 2025-11-28 | [Writing Grant Proposals, Problem Statements & Project Budgets](Day-28/README.md) |
| 29 | 2025-11-29 | [Technical Documentation — Writing Clear READMEs, RFCs & Architecture Decision Records](Day-29/README.md) |
| 30 | 2025-11-30 | [Capstone — Complete IEEE Conference Paper Template, BibTeX & Readability Checker](Day-30/README.md) |

## Building the Git history

```bash
python backdate_commit_pipeline.py
```

The script initialises Git if needed, asks for your empty GitHub repository URL and the minimum and maximum
number of commits per day (defaults 2 and 5), then creates commits whose author and committer dates follow the
November 2025 schedule (`+05:30`). It finally asks `Push all commits to origin main now? [y/N]`.
Note that these timestamps are set manually; use them to organise your own study log honestly, and do not
present them as a real day-by-day activity record where that would mislead others.

## Requirements

Python 3.8+, Git, and a LaTeX distribution (TeX Live or MiKTeX) for the `.tex` templates.
