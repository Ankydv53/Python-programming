i = 1
while(i <= 5):
    for idx in range(1,i):
        if(idx % 2 == 0):
            print("0",end="")
        if(idx % 2 != 0):
            print("1",end="")

    print("\n",end="")   
    i += 1 