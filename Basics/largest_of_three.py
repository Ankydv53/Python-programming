num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

large = num1
if(num2 > large):
    large = num2
if(num3 > large):
    large = num3

small = num1
if(num2 < small):
    small = num2
if(num3 < small):
    small = num3

print("\n\nThe largest number is ",large)
print("The smallest number is ",small)    