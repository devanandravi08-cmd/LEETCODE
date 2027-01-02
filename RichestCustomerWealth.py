
class Solution(object):
    def maximumWealth(self, accounts):
        max_wealth = 0

        for customer in accounts:
            total = 0

            for money in customer:
                total = total + money

            if total > max_wealth:
                max_wealth = total

        return max_wealth


# Create object
obj = Solution()

# Get input from user
accounts = []

n = int(input("Enter number of customers: "))

for i in range(n):
    row = list(map(int, input("Enter bank balances: ").split()))
    accounts.append(row)

# Call function
result = obj.maximumWealth(accounts)

print("Richest Customer Wealth =", result)
