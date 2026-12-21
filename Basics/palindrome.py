num = int(input("Enter number: "))
original =num
rev = 0
while(num > 0):
    rem = num % 10
    num //= 10
    rev = rev * 10 + rem

if(original == rev):
    print("NUmber is palindrome")   
else:
    print("NUmber is not palindrome")     