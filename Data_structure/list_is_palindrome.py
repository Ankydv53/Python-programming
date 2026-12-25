print("Enter Exit to stop input")
check = []
for inx in range(10000):
    seq = input("Enter sequence: ")
    if(seq == "exit"):
        break
    check.append(seq)

rev = check.copy()
rev.reverse()
    
if (check == rev):
    print("It's palindrome")
else:
    print("it's not palindrome")