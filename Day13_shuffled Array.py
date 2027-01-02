nums = [12, 45, 98, 29, 14, 7]
n = 3

result = []

for i in range(n):
    result.append(nums[i])
    result.append(nums[i + n])

print("Shuffled Array:", result)
