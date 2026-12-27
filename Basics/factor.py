num = int(input("Enter number: "))
fact = 1
for idx in range(1,num+1):
    fact *= idx

print("Factorial of", num ,"=" ,fact)    