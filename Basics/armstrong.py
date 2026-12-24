num = int(input("Enter a number: "))
total , original = 0 , num
power = len(str(original))
while(num > 0):
    rem = num % 10
    total += rem ** power
    num //= 10
print(total)
if(original == total):
    print("Number is armstrong")    
else:
    print("Number is not armstrong")