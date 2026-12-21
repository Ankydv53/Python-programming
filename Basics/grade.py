marks = float(input("Enter your marks: "))

grade = None
if (marks >= 0 and marks < 101):
    if(marks >= 90):
        grade ="A+ grade"
    elif(marks >= 80):
        grade = "A grade"
    elif(marks >= 70):
        grade = "B grade"
    elif(marks >= 55):
        grade = "C garde"
    elif(marks >= 40):
        grade = "D grade"
    elif(marks >= 30):
        grade = "PASS grade"
    else:
        grade = "FAIL"
else:
    grade = "INVALID MARKS"

print("YOUR SCORE = ",grade)