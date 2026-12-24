try:
    maths = float(input("Enter marks for MATHS: "))
    computer = float(input("Enter marks for COMPUTER: "))
    science = float(input("Enter marks for SCIENCE: "))
    english = float(input("Enter marks for ENGLISH: "))
    it = float(input("Enter marks for IT: "))
    total_marks = maths + computer + science + english + it
except ValueError:
    print("INAVLID MARKS, ENTER MARKS: ")

percent = (total_marks / 500 )*100
print("Total marks Obtained:",total_marks,"/500.00")
print("Total percent Obtained:",percent,"%")

    



