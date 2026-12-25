num = int(input("Enter number: "))
if(num % 3 == 0 and num % 5 == 0):
    print(f"{num} is divisible by 5 and 3 both")
else:
    print(f"{num} is not divisible by 5 and 3 both")