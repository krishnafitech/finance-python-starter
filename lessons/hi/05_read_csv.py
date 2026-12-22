# पाठ 5: एक छोटी CSV फ़ाइल पढ़ना
# csv मॉड्यूल हर पंक्ति को हेडर के नामों वाली डिक्शनरी के रूप में पढ़ता है।

import csv
from pathlib import Path

print("पाठ 5: एक छोटी CSV फ़ाइल पढ़ना")

# डेटा फ़ाइल lessons/data में है, इस पाठ के फ़ोल्डर के बगल में
data_file = Path(__file__).resolve().parent.parent / "data" / "expenses.csv"

totals = {}
with open(data_file, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        category = row["category"]
        if category not in totals:
            totals[category] = {"budget": 0.0, "actual": 0.0}
        # CSV के मान टेक्स्ट होते हैं, इसलिए float() से उन्हें संख्या बनाएँ
        totals[category]["budget"] += float(row["budget"])
        totals[category]["actual"] += float(row["actual"])

for category, t in totals.items():
    variance = t["actual"] - t["budget"]
    print(category, "बजट:", t["budget"], "असल:", t["actual"], "वेरिएंस:", variance)

grand_budget = sum(t["budget"] for t in totals.values())
grand_actual = sum(t["actual"] for t in totals.values())
print("कुल बजट:", grand_budget)
print("कुल असल खर्च:", grand_actual)
print("वेरिएंस %:", round((grand_actual - grand_budget) / grand_budget * 100, 1))
