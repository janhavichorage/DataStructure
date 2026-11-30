class Product:
    def __init__(self,p_id,name,price):
        self.p_id=p_id
        self.name=name
        self.price=price

    def display(self):
        print("product id:",self.p_id)
        print("product name:",self.name)
        print("product price:",self.price)

p1=Product(101,"book",190)
p1.display()