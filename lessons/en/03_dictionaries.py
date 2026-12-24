# Lesson 3: dictionaries for budget lines
# A dictionary links a key (the line name) to a value (the amount).

print("Lesson 3: dictionaries for budget lines")

budget = {"Rent": 15000, "Food": 8000, "Transport": 3000, "Internet": 1000}
actual = {"Rent": 15000, "Food": 9200, "Transport": 2500, "Internet": 1000}

# Loop over the keys and look up each amount
for line in budget:
    difference = actual[line] - budget[line]
    print(line, "budget:", budget[line], "actual:", actual[line], "difference:", difference)

# .values() gives just the amounts
print("Total budget:", sum(budget.values()))
print("Total actual:", sum(actual.values()))

# Add a new line by assigning to a new key
budget["Medical"] = 2000
print("Lines in budget now:", len(budget))
