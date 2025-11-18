"""Day 18 helper: convert results CSV text into a booktabs LaTeX table."""
import csv
import io

CSV_TEXT = """Method,Accuracy (%),F1 (%),Latency (ms)
Baseline_A,89.5,88.7,12.4
Baseline_B,90.1,89.3,15.8
Ours,91.2,90.4,13.1
"""
LOWER_IS_BETTER = {"Latency (ms)"}


def escape(text):
    """Escape LaTeX special characters in a cell."""
    for char, safe in {"&": r"\&", "%": r"\%", "_": r"\_", "#": r"\#"}.items():
        text = text.replace(char, safe)
    return text


def best_index(values, lower_better):
    """Return the row index holding the best numeric value."""
    numbers = [float(v) for v in values]
    target = min(numbers) if lower_better else max(numbers)
    return numbers.index(target)


def csv_to_latex(text, caption, label):
    """Build the table string from CSV text."""
    rows = list(csv.reader(io.StringIO(text)))
    header, body = rows[0], rows[1:]
    bold = {}
    for col in range(1, len(header)):
        column = [r[col] for r in body]
        bold[col] = best_index(column, header[col] in LOWER_IS_BETTER)
    lines = ["\\begin{table}[t]", "\\centering", f"\\caption{{{caption}}}", f"\\label{{tab:{label}}}",
             "\\begin{tabular}{l" + "c" * (len(header) - 1) + "}", "\\toprule",
             " & ".join(escape(h) for h in header) + " \\\\", "\\midrule"]
    for i, row in enumerate(body):
        cells = [escape(row[0])]
        for col in range(1, len(row)):
            cells.append(f"\\textbf{{{row[col]}}}" if bold[col] == i else row[col])
        lines.append(" & ".join(cells) + " \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
    return "\n".join(lines)


if __name__ == "__main__":
    print(csv_to_latex(CSV_TEXT, "Comparison of methods (best in bold).", "results"))
