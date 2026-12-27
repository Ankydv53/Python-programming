#its immutable
tup = (1,2,3,4,5)
print(type(tup))
print(tup)

for i in tup:
    print(i,end="")


print("\n",tup[0:3])

print("print(tup.index(4))=",tup.index(4))

print("print(tup.count(4))=",tup.count(4))