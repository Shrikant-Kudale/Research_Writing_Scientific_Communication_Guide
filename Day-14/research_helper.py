"""Day 14 helper: format one reference record as IEEE and APA strings."""

REFERENCE = {
    "authors": [("John", "Smith"), ("Ana Maria", "Lee")],
    "title": "Edge caching for video streaming",
    "journal": "IEEE Transactions on Networking",
    "volume": 12, "issue": 3, "pages": "100-110", "year": 2023,
}


def initials(first_names):
    """Turn 'Ana Maria' into 'A. M.'."""
    return " ".join(part[0].upper() + "." for part in first_names.split())


def ieee_authors(authors):
    """IEEE: initials first, 'and' before the last author."""
    names = [f"{initials(f)} {l}" for f, l in authors]
    if len(names) <= 2:
        return " and ".join(names)
    return ", ".join(names[:-1]) + ", and " + names[-1]


def apa_authors(authors):
    """APA: surname first, ampersand before the last author."""
    names = [f"{l}, {initials(f)}" for f, l in authors]
    if len(names) == 1:
        return names[0]
    return ", ".join(names[:-1]) + ", & " + names[-1]


def format_ieee(ref, number):
    return (f"[{number}] {ieee_authors(ref['authors'])}, \"{ref['title']},\" {ref['journal']}, "
            f"vol. {ref['volume']}, no. {ref['issue']}, pp. {ref['pages']}, {ref['year']}.")


def format_apa(ref):
    return (f"{apa_authors(ref['authors'])} ({ref['year']}). {ref['title']}. "
            f"{ref['journal']}, {ref['volume']}({ref['issue']}), {ref['pages']}.")


if __name__ == "__main__":
    print(format_ieee(REFERENCE, 1))
    print(format_apa(REFERENCE))
