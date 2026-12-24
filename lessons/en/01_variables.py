# Lesson 1: variables and arithmetic with money
# A variable is a name that holds a value. Amounts here are in rupees.

print("Lesson 1: variables and arithmetic with money")

salary = 50000  # monthly salary
rent = 15000
food = 8000
transport = 3000

# Add the costs, then subtract them from the salary
expenses = rent + food + transport
savings = salary - expenses
print("Total expenses:", expenses)
print("Savings:", savings)

# Savings rate as a percent of salary
savings_rate = savings / salary * 100
print("Savings rate %:", round(savings_rate, 1))

# Tax on a purchase. round() keeps two decimal places.
price = 1200
tax_rate = 0.18
tax = price * tax_rate
print("Tax:", round(tax, 2))
print("Price with tax:", round(price + tax, 2))
