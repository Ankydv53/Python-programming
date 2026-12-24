num = int(input("Enter a number: "))
# per = nper = 0
# for num in range(1,11):
sum = 0
for idx in range(1,num):
    if(num % idx == 0):
        sum += idx
if(num == sum):
    print(f"The number {num} is a perfect number")
    # per += 1
else:
    print(f"The number {num} is not a perfect number")    
    # nper += 1

# print(f"Perfect = {per} and Non perfect = {nper}")