"""Day 22 helper: h-index, i10-index, 2-year impact factor and CiteScore calculators."""
import statistics


def h_index(citations):
    """Largest h such that h papers have at least h citations."""
    ranked = sorted(citations, reverse=True)
    h = 0
    for position, cites in enumerate(ranked, start=1):
        if cites >= position:
            h = position
        else:
            break
    return h


def i10_index(citations):
    """Number of papers with at least ten citations."""
    return sum(1 for c in citations if c >= 10)


def impact_factor(citations_this_year, citable_prev_two_years):
    """2-year impact factor = citations in year Y / citable items in Y-1 and Y-2."""
    if citable_prev_two_years == 0:
        raise ValueError("no citable items")
    return citations_this_year / citable_prev_two_years


def cite_score(citations_four_years, documents_four_years):
    """CiteScore = citations over 4 years / documents published in those 4 years."""
    return citations_four_years / documents_four_years


def profile(citations):
    """Return a small bibliometric profile for an author."""
    return {
        "papers": len(citations),
        "total_citations": sum(citations),
        "h_index": h_index(citations),
        "i10_index": i10_index(citations),
        "median_citations": statistics.median(citations),
    }


if __name__ == "__main__":
    author = [48, 25, 12, 10, 9, 5, 3, 1, 0]
    print(profile(author))
    print("Impact factor:", round(impact_factor(1260, 420), 2))
    print("CiteScore:", round(cite_score(5200, 1900), 2))
