"""Day 26 helper: check a poster specification against layout rules of thumb."""
import json

RULES = {"title_pt_min": 72, "heading_pt_min": 36, "body_pt_min": 24,
         "words_min": 300, "words_max": 800, "max_fonts": 2}


def word_count(sections):
    """Total words across all poster sections."""
    return sum(len(text.split()) for text in sections.values())


def check_poster(spec):
    """Return (passed, problems) for a poster specification dictionary."""
    problems = []
    if spec["title_pt"] < RULES["title_pt_min"]:
        problems.append(f"title {spec['title_pt']} pt is below {RULES['title_pt_min']} pt")
    if spec["heading_pt"] < RULES["heading_pt_min"]:
        problems.append(f"headings {spec['heading_pt']} pt are below {RULES['heading_pt_min']} pt")
    if spec["body_pt"] < RULES["body_pt_min"]:
        problems.append(f"body text {spec['body_pt']} pt is below {RULES['body_pt_min']} pt")
    words = word_count(spec["sections"])
    if words > RULES["words_max"]:
        problems.append(f"{words} words is too dense (max {RULES['words_max']})")
    if words < RULES["words_min"]:
        problems.append(f"{words} words may be too sparse to explain the work")
    if len(spec["fonts"]) > RULES["max_fonts"]:
        problems.append("use at most two typefaces")
    if not spec.get("qr_code"):
        problems.append("add a QR code to the paper or repository")
    return not problems, problems


def figure_ratio(spec):
    """Share of poster area given to figures (aim for about 40-60%)."""
    return spec["figure_area"] / spec["total_area"]


if __name__ == "__main__":
    spec = {
        "title_pt": 84, "heading_pt": 40, "body_pt": 20, "fonts": ["Helvetica", "Georgia", "Courier"],
        "qr_code": False, "figure_area": 0.30, "total_area": 1.0,
        "sections": {"intro": "Edge caching lowers latency. " * 40, "methods": "We use LRU and LFU. " * 40,
                     "results": "Hit rate improves by twelve percent. " * 30},
    }
    ok, issues = check_poster(spec)
    print("Poster OK" if ok else "Poster needs work:")
    for issue in issues:
        print(" -", issue)
    print(f"Figure area: {figure_ratio(spec):.0%} (aim for 40-60%)")
    print(json.dumps({"words": word_count(spec["sections"])}))
