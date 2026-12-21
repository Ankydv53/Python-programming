try:
    digits = int(input("Enter digits: "))
except ValueError:
    print("Invalid input. Please enter an integer.")

    digits = int(input("Enter digits: "))
    original = digits
    rem = sum = 0

    while(digits > 0):
        rem = digits % 10
        digits //= 10
        sum = sum + rem

    print("Sum of ",original," =",sum)
