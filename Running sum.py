nums = [1, 2, 3, 4]

total = 0
result = []

for num in nums:
    total += num
    result.append(total)

print("Running Sum:", result)
