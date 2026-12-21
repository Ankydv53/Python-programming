age = int(input("Enter your age: "))
if(age > 0):
    if(age < 18):
        print("NOT VALID AGE FOR VOTTING")
    elif(age < 101):
        print("VALID AGE FOR VOTTING")
    else:
        print("INVAID AGE")
else:
    print("INVALID AGE")        