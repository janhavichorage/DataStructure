class Employee:
    def __init__(self,salary):

        self.__salary=salary

    def display(self):

        
        print("salary:",self.__salary)


    def get_salary(self):
        return self.__salary

    def set_salary(self,salary):
        if salary>0:
            self.__salary=salary
            print("salary updated ")

        else:
            print("invalid salary")

e1=Employee(60000)

print("orignal salary:",e1.get_salary())

e1.set_salary(90000)

print("updated marks;",e1.get_salary())

e1.display()

e1.set_salary(90000)



    