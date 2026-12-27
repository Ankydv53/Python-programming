class student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def show(self):
        print(self.name,self.marks)

s1 = student("Ankit",53)
s2 = student("Rohit",75)        

s1.show()
s2.show()