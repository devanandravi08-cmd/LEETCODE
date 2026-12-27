
class Solution(object):
    def numberOfMatches(self, n):
        matches = 0

        while n > 1:
            matches = matches + (n // 2)
            n = (n // 2) + (n % 2)

        return matches


obj = Solution()

n = int(input("Enter number of teams: "))

result = obj.numberOfMatches(n)

print("Total number of matches =", result)
