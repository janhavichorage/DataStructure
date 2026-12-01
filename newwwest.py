class Student:
    def __init__(self,marks):
        
        self.__marks=marks

    def display(self):
        
        print("student marks",self.__marks)

    def get_marks(self):
         return self.__marks

    def set_marks(self,marks):
        if marks >0 and marks<101:
            self.__marks=marks
            print("marks updated")
        else:
            print("invalid marks")

s1=Student(60)

print("orignal marks:",s1.get_marks())
s1.set_marks(90)
print("updated marks:",s1.get_marks())

s1.display()
s1.set_marks(120)
