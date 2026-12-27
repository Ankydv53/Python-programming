info = {
    "name" : "",
    "surname" : "",
    "age" : None
}


for i in info:
    info[i] = input(f"Enter {i}: ")
    
for i in info:
    print(i,"=",info[i])

