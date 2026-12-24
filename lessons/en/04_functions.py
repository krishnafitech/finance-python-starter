# Lesson 4: functions for variance percent
# A function is a named block of code you can reuse with different inputs.

print("Lesson 4: functions for variance percent")


def variance_pct(actual, budget):
    """Return how far actual is from budget, as a percent of budget."""
    if budget == 0:
        return None  # dividing by zero is not allowed, so return nothing
    return (actual - budget) / budget * 100


print("Food variance %:", round(variance_pct(9200, 8000), 1))
print("Transport variance %:", round(variance_pct(2500, 3000), 1))
print("Line with no budget:", variance_pct(500, 0))


def is_over(actual, budget, limit_pct):
    """True when spending is over budget by more than limit_pct percent."""
    v = variance_pct(actual, budget)
    return v is not None and v > limit_pct


limit = 10
print("Limit %:", limit)
print("Food over the limit:", is_over(9200, 8000, limit))
print("Transport over the limit:", is_over(2500, 3000, limit))
