"""Day 17 helper: generate LaTeX snippets for equations, algorithms and booktabs tables."""


def equation(expression, label=None):
    """Wrap an expression in a numbered equation environment."""
    lab = f"\\label{{eq:{label}}}\n  " if label else ""
    return f"\\begin{{equation}}\n  {lab}{expression}\n\\end{{equation}}"


def booktabs_table(header, rows, caption, label, align=None):
    """Return a booktabs table. Alignment defaults to left then centred columns."""
    align = align or "l" + "c" * (len(header) - 1)
    lines = ["\\begin{table}[t]", "\\centering", f"\\caption{{{caption}}}", f"\\label{{tab:{label}}}",
             f"\\begin{{tabular}}{{{align}}}", "\\toprule"]
    lines.append(" & ".join(header) + " \\\\")
    lines.append("\\midrule")
    for row in rows:
        lines.append(" & ".join(str(cell) for cell in row) + " \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
    return "\n".join(lines)


def algorithm(name, inputs, outputs, steps):
    """Return an algorithmic block using algpseudocode commands."""
    body = "\n".join(f"  \\State {s}" for s in steps)
    return (f"\\begin{{algorithm}}[t]\n\\caption{{{name}}}\n\\begin{{algorithmic}}[1]\n"
            f"  \\Require {inputs}\n  \\Ensure {outputs}\n{body}\n\\end{{algorithmic}}\n\\end{{algorithm}}")


if __name__ == "__main__":
    print(equation(r"\mathrm{MSE}=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^2", "mse"))
    print()
    print(booktabs_table(["Method", "Acc.", "F1"], [["Baseline", 89.5, 88.7], ["Ours", 91.2, 90.4]],
                         "Accuracy (\\%) on the test set.", "acc"))
    print()
    print(algorithm("LRU cache lookup", "key $k$", "value or miss",
                    ["$v \\gets \\textsc{Get}(k)$", "\\If{$v$ is found} move $k$ to front \\EndIf", "\\Return $v$"]))
