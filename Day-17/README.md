# Day 17 - Typesetting Mathematical Equations, Algorithms & Tables in LaTeX (`booktabs`)

**Date:** 2025-11-17  |  **Level:** Undergraduate / junior

## Overview

Scientific papers need clean equations, algorithm listings and professional tables. LaTeX handles all three with `amsmath`, `algorithm`/`algpseudocode` and `booktabs`.

## Core Rules and Concepts

1. Number important equations with the `equation` environment and refer to them with `\eqref{}`.
2. Define every symbol right after the equation where it first appears.
3. Use `booktabs` rules (`\toprule`, `\midrule`, `\bottomrule`) and avoid vertical lines.
4. Put table captions above the table and figure captions below the figure.
5. Use `algorithm` + `algpseudocode` with numbered lines and clear inputs and outputs.

## Checklist

- [ ] Symbols defined
- [ ] Equations numbered when referenced
- [ ] Tables use booktabs
- [ ] Captions positioned correctly
- [ ] Algorithm has Input and Output

## Template / Syntax Reference

```latex
\begin{equation}\label{eq:mse}
  \mathrm{MSE} = \frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^2
\end{equation}
where $y_i$ is the true value and $\hat{y}_i$ the prediction (Eq.~\eqref{eq:mse}).

\begin{table}[t]\centering\caption{Accuracy (\%).}
\begin{tabular}{lcc}\toprule
Method & Acc. & F1 \\ \midrule
Baseline & 89.5 & 88.7 \\
Ours & \textbf{91.2} & \textbf{90.4} \\ \bottomrule
\end{tabular}\end{table}
```

## Python Helper: `research_helper.py`

Run the script and paste the printed snippets into your `.tex` file. Add `\usepackage{amsmath,booktabs,algorithm,algpseudocode}` to the preamble. `equations_demo.tex` compiles on its own.

```bash
python research_helper.py
```

The script is self-contained, uses only the Python standard library and is commented line by line for study. Modify the sample data at the bottom to practise with your own text or numbers.

Additional files in this folder: `equations_demo.tex`.

## Library Spotlight: `string`

`string` provides Template-based text generation.

```python
rows = [["A", 1], ["B", 2]]
print(" \\\\\n".join(" & ".join(map(str, r)) for r in rows))
```

## Practice Exercises

1. Typeset the formula for standard deviation and define each symbol.
2. Convert a plain table into a booktabs table.
3. Write an algorithm block for binary search.

## Navigation

- Previous: Day 16 - Introduction to LaTeX for Scientific Papers (`article`, `IEEEtran` & Sections)
- Next: Day 18 - Python-to-LaTeX Results Table Generator Script (`csv` to `.tex`)

> Revision note (2025-11-17, pass 1): clarified wording and examples.

> Revision note (2025-11-17, pass 2): tightened the checklist and exercises.

> Revision note (2025-11-17, pass 3): added a usage reminder for the helper script.

> Revision note (2025-11-17, pass 4): proofread the guide and fixed small typos.

> Revision note (2025-11-17, pass 5): improved the structure of the examples.
