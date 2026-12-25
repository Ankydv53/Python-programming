listx = [1,4,6,7,8,9,6,8,9,12,43,1,2,64,0,4,32,1,3,4,2]
max , min = listx[1] , listx[1]
for idx in range(len(listx)):
    if(listx[idx] > max):
        max = listx[idx]
    if(listx[idx] < min):
        min = listx[idx]

print(f"max={max} and min={min}")        
