todo = []
while(1):
    print("1.Display  todo\n2.Add todo by index \n3.Remove todo by index\n4.Clear todo\nTo exit press any other")

    choice = int(input("Enter choice: "))

    if(choice == 1):
        print("TODO LIST:")
        for idx in range(len(todo)):
            print(todo[idx])
        print("\n\n")

    elif(choice == 2):
        index = int(input("Enter index: "))
        add1 = input("Enter todo: ")
        todo.insert(index-1,add1)
        print("Todo updated")
        print("\n\n")

    elif(choice == 3):
        index = int(input("Enter index: "))
        todo.pop(index-1)
        print("Todo updated")
        print("\n\n")
        
    elif(choice == 4):
        todo.clear()
        print("Todo reset")
        print("\n\n")
    else:
        break
