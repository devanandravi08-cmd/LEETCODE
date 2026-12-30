
class Solution(object):
    def isPalindrome(self, x):
        original = x
        reverse = 0

        while x > 0:
            digit = x % 10
            reverse = reverse * 10 + digit
            x = x // 10

        if original == reverse:
            return True
        else:
            return False


# Create object
obj = Solution()

# Get input from user
x = int(input("Enter a number: "))

# Check palindrome
result = obj.isPalindrome(x)

print("Is Palindrome:", result)
