# Lesson 5: reading a small CSV file
# The csv module reads each row as a dictionary keyed by the header.

import csv
from pathlib import Path

print("Lesson 5: reading a small CSV file")

# The data file sits in lessons/data, next to this lesson's folder
data_file = Path(__file__).resolve().parent.parent / "data" / "expenses.csv"

totals = {}
with open(data_file, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        category = row["category"]
        if category not in totals:
            totals[category] = {"budget": 0.0, "actual": 0.0}
        # CSV values are text, so turn them into numbers with float()
        totals[category]["budget"] += float(row["budget"])
        totals[category]["actual"] += float(row["actual"])

for category, t in totals.items():
    variance = t["actual"] - t["budget"]
    print(category, "budget:", t["budget"], "actual:", t["actual"], "variance:", variance)

grand_budget = sum(t["budget"] for t in totals.values())
grand_actual = sum(t["actual"] for t in totals.values())
print("Total budget:", grand_budget)
print("Total actual:", grand_actual)
print("Variance %:", round((grand_actual - grand_budget) / grand_budget * 100, 1))
