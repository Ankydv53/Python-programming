num = int(input("Enter a number: "))
sum , original = 0 , num

while(num > 0):
    rem = num % 10
    sum += rem ** len(str(original))
    num //= 10
print(sum)
if(original == sum):
    print("Number is armstrong")    
else:
    print("Number is not armstrong")