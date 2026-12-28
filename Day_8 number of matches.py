class Solution:
    def numberOfMatches(self, n):
        count = 0

        while n > 1:
            if n % 2 == 0:
                count += n // 2
                n = n // 2
            else:
                count += n // 2
                n = n // 2 + 1

        return count

s = Solution()
n = int(input("Enter number of teams: "))
ans = s.numberOfMatches(n)
print("Total matches:", ans)
