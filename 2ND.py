"""2.	An App for Mobile hosting provider charges- $0.51 per hour how much does it
 cost to operator per day, per week, per month?
 how many days can i operate one server with$918?"""

HOURLY_RATE = 0.51
BUDGET = 918

# Calculations
cost_per_day = HOURLY_RATE * 24
cost_per_week = cost_per_day * 7
cost_per_month = cost_per_day * 30.44

# Days a server can operate with the given budget
days_operable = BUDGET / cost_per_day

print(f"Cost per day:   ${cost_per_day:,.2f}")
print(f"Cost per week:  ${cost_per_week:,.2f}")
print(f"Cost per month (approx): ${cost_per_month:,.2f}")
print("-" * 36)
print(f"Days a server can operate with ${BUDGET:,.2f}: {int(days_operable)} days")
