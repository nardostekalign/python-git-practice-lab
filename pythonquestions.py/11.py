def mySqrt(x):
    i = 0

    while i * i <= x:
        i += 1

    return i - 1


x = int(input("Enter a non-negative number: "))

if x < 0:
    print("Please enter a non-negative number")
else:
    print(mySqrt(x))