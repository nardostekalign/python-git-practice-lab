def isPalindrome(x):
    number = str(x)

    if number == number[::-1]:
        return True
    else:
        return False


x = int(input("Enter a number: "))

print(isPalindrome(x))