def palindrome(item=[]):
    copy_item = item.copy()
    copy_item.reverse()
    if(item == copy_item):
        print(f"{item} is palindrome")
    else:
        print(f"{item} is not palindrome")


while(1):
    print("Enter 0 to exit program")
    item = []
    count = int(input("Enter range of list: "))
    if(count <= 0):
        break
    for idx in range(count):
        item.append(input(f"Enter {idx+1} item: "))
    palindrome(item)
    print("\n\n")



