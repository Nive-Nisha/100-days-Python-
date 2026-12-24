n = int(input("Enter a number: "))

for i in range(1, 2*n+1):
    if i % 2 == 0 and i % n == 0:
        print(i)
        break
