def palindrome(num):
    original = num ;rev = 0
    while(num > 0):
        rem = num % 10 
        rev = rev * 10 + rem
        num //= 10

    if(original == rev):
        print(f"{original} Number is palindrome")
    else:
        print(f"{original} Number is not palindrome")

num = int(input("Enter number to get if its palindrome: "))
palindrome(num)