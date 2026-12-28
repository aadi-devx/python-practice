num = int(input("Enter a number: "))

# Negative numbers are not palindromes
if num < 0:
    print(f"{num} is not a palindrome.")
else:
    original = num
    reversed_num = 0

    while num > 0:
        digit = num % 10
        reversed_num = (reversed_num * 10) + digit
        num //= 10

    if original == reversed_num:
        print(f"{original} is a palindrome.")
    else:
        print(f"{original} is not a palindrome.")