num = int(input("Enter number: "))
a , b , c = 0 , 1 , 0
print("Fibonacci sequence =")
for idx in range(num):
    print(a,end=" ")
    c = a+b
    a = b
    b = c
  