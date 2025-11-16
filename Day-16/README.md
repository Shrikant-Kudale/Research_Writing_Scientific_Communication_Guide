# Day 16 - Introduction to LaTeX for Scientific Papers (`article`, `IEEEtran` & Sections)

**Date:** 2025-11-16  |  **Level:** Undergraduate / junior

## Overview

LaTeX separates content from formatting, handles equations and references well, and is the standard in many engineering venues. You will write a minimal paper using `article` and the `IEEEtran` conference class.

## Core Rules and Concepts

1. Every document has a preamble (`\documentclass`, packages) and a body inside `\begin{document}`.
2. Use `\section{}`, `\subsection{}` and `\label{}` / `\ref{}` for structure and cross-references.
3. Cite with `\cite{key}` and generate the list with `\bibliographystyle{IEEEtran}` and `\bibliography{references}`.
4. Leave a blank line to start a new paragraph; do not use `\\` to make paragraphs.
5. Compile with `pdflatex`, then `bibtex`, then `pdflatex` twice.

## Checklist

- [ ] Document compiles without errors
- [ ] Labels and refs resolve
- [ ] Bibliography appears
- [ ] Figures use `\includegraphics`
- [ ] Class matches the venue template

## Template / Syntax Reference

```latex
\documentclass[conference]{IEEEtran}
\usepackage{amsmath,graphicx}
\begin{document}
\title{My First Paper}
\author{\IEEEauthorblockN{A. Student}}
\maketitle
\begin{abstract}One paragraph summary.\end{abstract}
\section{Introduction}\label{sec:intro}
See Section~\ref{sec:intro} and \cite{keshav2007read}.
\bibliographystyle{IEEEtran}
\bibliography{references}
\end{document}
```

## Python Helper: `research_helper.py`

Run the script to print a ready-to-compile `.tex` file, redirect the output into `paper.tex` with `python research_helper.py > paper.tex`, and compile it. `paper_template.tex` in this folder is a hand-written starter you can edit directly.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

Additional files in this folder: `paper_template.tex`.

## Library Spotlight: `string`

`string` provides Template-based text generation.

```python
from string import Template
print(Template("\\section{$name}").substitute(name="Methods"))
```

## Practice Exercises

1. Compile the starter template and add a figure.
2. Add two citations and confirm they appear.
3. Switch the class from `IEEEtran` to `article` and compare.

## Navigation

- Previous: Day 15 - Managing References with BibTeX & Automated `.bib` Validator in Python
- Next: Day 17 - Typesetting Mathematical Equations, Algorithms & Tables in LaTeX (`booktabs`)

> Revision note (2025-11-16, pass 1): clarified wording and examples.

> Revision note (2025-11-16, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-16, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-16, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-16, pass 5): improved the structure of the examples.
