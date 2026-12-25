while(1):
    print("==================CALCULATOR=======================")
    print("1.start calculator\n2.exit program")
    oper = int(input("Enter your choice: "))

    if(oper == "exit" or oper == 2):
        break
    else:
        try:
            problem = input("Enter arathmatic question: ")
            num1 , choice , num2 = problem.split(" ")
            num1 , num2 = float(num1) ,float(num2)
        except ValueError:
            print("Invalid problem")
            print("\n")
            continue

        try:

            if(choice == '+'):
                print(num1,"+",num2,"=",num1+num2)
                print("\n")
            elif(choice == "-"):
                print(num1,"-",num2,"=",num1-num2)
                print("\n")
            elif(choice == "*"):
                print(num1,"*",num2,"=",num1*num2)
                print("\n")
            elif(choice == "%"):
                print(num1,"%",num2,"=",num1%num2)
                print("\n")
            elif(choice == "/"):
                print(num1,"/",num2,"=",num1/num2)
                print("\n")
            elif(choice == "//"):
                print(num1,"//",num2,"=",num1//num2)
                print("\n")
            elif(choice == "**"):
                print(num1,"**",num2,"=",num1**num2)
                print("\n")
            else:
                print("Enter valid choice")
        except TypeError:
            print("Enter valid choice")
            print("\n")
            continue
