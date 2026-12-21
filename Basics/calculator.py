num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

choice = str(input("Enter choice [+,-,*,%,/]:"))

if(choice == '+'):
    print(num1,"+",num2,"=",num1+num2)
elif(choice == "-"):
    print(num1,"-",num2,"=",num1-num2)
elif(choice == "*"):
    print(num1,"*",num2,"=",num1*num2)
elif(choice == "%"):
    print(num1,"%",num2,"=",num1%num2)
elif(choice == "/"):
    print(num1,"/",num2,"=",num1/num2)
else:
    print("Enter valid choice")