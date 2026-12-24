num1 = int(input("Enter 1st number: "))
num2 = int(input("Enter 2nd number: "))
lcm = 0
if(num1 > num2):
    l_num = num1
else:
    l_num = num2

for idx in range(l_num,num1*num2+1):
    if(idx % num1 == 0 and idx % num2 == 0):
        lcm = idx
        break

print(f"Lcm of {num1} and {num2} is {lcm}")
