
class Solution(object):
    def shuffle(self, nums, n):
        result = []

        for i in range(n):
            result.append(nums[i])
            result.append(nums[i + n])

        return result


# Create object
obj = Solution()

# Get input from user
nums = list(map(int, input("Enter array elements: ").split()))
n = int(input("Enter n: "))

# Call function
result = obj.shuffle(nums, n)

# Display output
print("Shuffled Array =", result)
