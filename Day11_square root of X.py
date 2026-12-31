class Solution:
    def mySqrt(self, x):
        i = 0

        while i * i <= x:
            i += 1

        return i - 1

s = Solution()
x = int(input("Enter a number: "))
print("Square root:", s.mySqrt(x))
