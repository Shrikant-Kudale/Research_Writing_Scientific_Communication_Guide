"""Day 16 helper: generate a minimal LaTeX paper skeleton from a Python dictionary."""
from string import Template

PREAMBLE = Template(r"""\documentclass[$options]{$docclass}
\usepackage{amsmath,graphicx,booktabs}
\title{$title}
\author{$author}
\begin{document}
\maketitle
""")


def section(name, body, level=1):
    """Return a LaTeX sectioning command followed by body text."""
    command = {1: "section", 2: "subsection", 3: "subsubsection"}[level]
    label = name.lower().replace(" ", "-")
    return f"\\{command}{{{name}}}\\label{{sec:{label}}}\n{body}\n"


def escape_latex(text):
    """Escape characters that have special meaning in LaTeX."""
    replacements = {"&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_"}
    for char, safe in replacements.items():
        text = text.replace(char, safe)
    return text


def build_paper(meta, sections):
    """Assemble a full .tex string."""
    parts = [PREAMBLE.substitute(meta)]
    if "abstract" in meta:
        parts.append("\\begin{abstract}\n" + escape_latex(meta["abstract"]) + "\n\\end{abstract}\n")
    for name, body in sections:
        parts.append(section(name, escape_latex(body)))
    parts.append("\\bibliographystyle{IEEEtran}\n\\bibliography{references}\n\\end{document}\n")
    return "\n".join(parts)


if __name__ == "__main__":
    meta = {"options": "conference", "docclass": "IEEEtran", "title": "Edge Caching Study",
            "author": "A. Student", "abstract": "We improve hit rate by 12% on three traces."}
    secs = [("Introduction", "Caching reduces latency."), ("Methods", "We use LRU_K & LFU.")]
    print(build_paper(meta, secs))
