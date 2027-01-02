accounts = [[1, 2, 3], [3, 2, 1]]

wealth = []

for customer in accounts:
    total = sum(customer)
    wealth.append(total)

print("Richest Customer Wealth:", max(wealth))
