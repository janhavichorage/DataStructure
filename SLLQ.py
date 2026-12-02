class Node:
    def __init__(self,P_id,P_name,quantity,price):
         self.P_id=P_id
         self.P_name=P_name
         self.quantity=quantity
         self.price=price
         self.next=None

class SSL:
    def append(self,new_node):
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new_node


    
     

