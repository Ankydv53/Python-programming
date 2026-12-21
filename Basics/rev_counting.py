num = int(input("Enter number: "))
for i in range(0,num+1):
    num -= 1
    if(num <= 0):
        break
    print(num)
