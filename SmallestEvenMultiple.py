
class Solution(object):
    def smallestEvenMultiple(self, n):
        if n % 2 == 0:
            return n
        else:
            return n * 2

obj = Solution()

n = int(input("Enter a number: "))

result = obj.smallestEvenMultiple(n)

print("Smallest Even Multiple =", result)
