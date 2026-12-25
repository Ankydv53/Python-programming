str = "ankit yadav"
name , surname = str.split(" ")
print("Hello, welcome ",name)

length = len(name)
print("NAME LENGTH =",length)

print("a in str = ",str.count("a"))

print("str in lower = ",str.lower())

print("str in captalize = ",str.capitalize())

print("str in upper = ",str.upper())


if(str.endswith("yadav")):
    print("Ahir")
