
x = int(input("Enter a number: "))

left = 0
right = x

while left <= right:
    mid = (left + right) // 2

    if mid * mid <= x:
        left = mid + 1
    else:
        right = mid - 1

print(right)
