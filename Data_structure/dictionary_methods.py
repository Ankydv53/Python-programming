student = {}
student["Name"] = input("Enter student name: ")
student["class"] = input("Enter student class: ")
student["age"] = int(input("Enter student age: "))

for idx in student:
    print(idx,"=",student[idx])

print("len(student): ",len(student))
print(student.update({"city" : input("Enter city name:")}))

print(student.keys())
print(student.values())
print(student.items())
print(student.get("Work")) 
#this will not throw
#industrail level pe ye use hota hai , naki print(student["Work"])
