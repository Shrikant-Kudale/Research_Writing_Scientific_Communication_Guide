"""Day 28 helper: compute a project budget total from CSV text and check a problem statement."""
import csv
import io
import json
import re

BUDGET_CSV = """category,item,quantity,unit_cost
Equipment,GPU workstation,1,2400
Personnel,Research assistant (months),6,500
Travel,Conference registration,1,450
Publication,Open access fee,1,900
"""
INDIRECT_RATE = 0.10  # example overhead rate; use the funder's actual rule


def load_budget(text):
    """Parse CSV text into a list of dictionaries with numeric totals."""
    items = []
    for row in csv.DictReader(io.StringIO(text)):
        row["quantity"] = int(row["quantity"])
        row["unit_cost"] = float(row["unit_cost"])
        row["total"] = row["quantity"] * row["unit_cost"]
        items.append(row)
    return items


def summarise(items, indirect=INDIRECT_RATE):
    """Group totals by category and add indirect costs."""
    by_category = {}
    for item in items:
        by_category[item["category"]] = by_category.get(item["category"], 0) + item["total"]
    direct = sum(by_category.values())
    return {"by_category": by_category, "direct": direct,
            "indirect": round(direct * indirect, 2), "grand_total": round(direct * (1 + indirect), 2)}


def check_problem_statement(text):
    """Check for evidence, impact and a gap in a problem statement."""
    return {
        "mentions evidence/citation": bool(re.search(r"\[\d+\]|\(\w+,? \d{4}\)", text)),
        "mentions impact/number": bool(re.search(r"\d", text)),
        "mentions gap": bool(re.search(r"\b(however|lack|limited|no existing|unclear)\b", text.lower())),
    }


if __name__ == "__main__":
    summary = summarise(load_budget(BUDGET_CSV))
    print(json.dumps(summary, indent=2))
    statement = "Rural clinics lose 30% of records [1]. However, existing tools are limited to urban hospitals."
    print(check_problem_statement(statement))
