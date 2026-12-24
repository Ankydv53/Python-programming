num = int(input("Enter a number: "))
count = 0
if(num == 2):
    print(f"{num} is prime")
elif(num <= 1):
    print(f"{num} is not prime")
elif(num > 2):
    for idx in range(2,num):
        if(num % idx == 0):
            count += 1
            break
    if(count > 0):
        print(f"{num} is not prime")
    else:
        print(f"{num} is prime")

