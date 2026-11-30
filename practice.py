class Product:
    def __init__(self,p_id,name,price):
        self.p_id=p_id
        self.name=name
        self.price=price

    def display(self):
        print("product id:",self.p_id)
        print("product name:",self.name)
        print("product price:",self.price)
print("product 1 details")
p_id=int(input("enter your product Id:"))
name=input("enter your  product name:")
price=(input("enter product price:"))

print("product 2 deatils")

p_id2=int(input("enter your product Id:"))
name2=input("enter your product name:")
price2=(input("enter product price:"))

p1=Product(p_id,name,price)
p2=Product(p_id2,name2,price2)


p1.display()
p2.display()
