class Employeee:
    def __init__(self,E_id,name,salary):
        self.E_id=E_id
        self.name=name
        self.salary=salary
    def display(self):
        print("Enter id:",self.E_id)
        print("Enter name:",self.name)
        print("Enter salary:",self.salary)

E_id=int(input("Enter your id:"))
name=input("Enter your name:")
salary=int(input("Enter salary:"))

e1=Employeee(E_id,name,salary)
e1.display()
