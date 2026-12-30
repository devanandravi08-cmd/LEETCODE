
n = int(input("Enter a number: "))

if n > 0 and (n & (n - 1)) == 0:
    print("True - It is a Power of Two")
else:
    print("False - It is not a Power of Two")
