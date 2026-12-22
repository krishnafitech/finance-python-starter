# पाठ 3: बजट लाइनों के लिए डिक्शनरी
# डिक्शनरी एक की (लाइन का नाम) को एक मान (रकम) से जोड़ती है।

print("पाठ 3: बजट लाइनों के लिए डिक्शनरी")

budget = {"Rent": 15000, "Food": 8000, "Transport": 3000, "Internet": 1000}
actual = {"Rent": 15000, "Food": 9200, "Transport": 2500, "Internet": 1000}

# हर की पर लूप चलाएँ और उसकी रकम देखें
for line in budget:
    difference = actual[line] - budget[line]
    print(line, "बजट:", budget[line], "असल:", actual[line], "अंतर:", difference)

# .values() सिर्फ़ रकम देता है
print("कुल बजट:", sum(budget.values()))
print("कुल असल खर्च:", sum(actual.values()))

# नई की पर मान रखकर नई लाइन जोड़ें
budget["Medical"] = 2000
print("अब बजट में लाइनें:", len(budget))
