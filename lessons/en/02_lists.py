# Lesson 2: lists and totals
# A list holds many values in order, inside square brackets.

print("Lesson 2: lists and totals")

monthly_sales = [120000, 135000, 128000, 142000, 150000, 138000]
print("Monthly sales:", monthly_sales)

# sum() adds every value. len() counts the values.
total = sum(monthly_sales)
average = total / len(monthly_sales)
print("Total sales:", total)
print("Average per month:", round(average, 2))
print("Highest sales:", max(monthly_sales))
print("Lowest sales:", min(monthly_sales))

# A for loop visits each value in turn. Here it builds a running total.
running = 0
for amount in monthly_sales:
    running = running + amount
    print("Running total:", running)
