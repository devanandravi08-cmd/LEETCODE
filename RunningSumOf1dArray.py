
class Solution(object):
    def runningSum(self, nums):
        result = []
        total = 0

        for i in nums:
            total = total + i
            result.append(total)

        return result


# Create object
obj = Solution()

# Get input from user
nums = list(map(int, input("Enter numbers separated by spaces: ").split()))

# Call function
result = obj.runningSum(nums)

# Display output
print("Running Sum =", result)
