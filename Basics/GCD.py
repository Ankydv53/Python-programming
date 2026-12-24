num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

gcd = 1

if(num1 < num2):
    c_small = num1
else:
    c_small = num2
for idx in range(2,c_small+1):
    if(num1 % idx == 0 and num2 % idx == 0):
        gcd = idx

print(f"GCD OF {num1} and {num2} is {gcd}")        