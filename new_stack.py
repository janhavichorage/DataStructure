class Node:
    def __init__(self,value):
        self.data=value
        self.next=None

class Stack:
    def __init__(self):
        self.top=None

    def isempty(self):
        return self.top is None
    
    def push(self,new_node):
        new_node.next=self.top
        self.top=new_node

    def print(self):
        temp = self.top
        print("Id is:")
        while temp:
            print(temp.data)
            temp=temp.next

    def pop(self):
        if self.isempty():
            print("stack is empty")
        else:
            temp=self.top
            cancelled=temp.data
            self.top=self.top.next
            temp=None
            return cancelled
        
    def cancel_ticket(self):
        ticket=self.pop()

        if ticket is not None:
            print("tickett cansal:",ticket)
    
    def search(self,key):
        temp=self.top
        while temp:
            if temp.data==key:
                print("ticket found:",key)
                return
            temp=temp.next
        print("ticket not found")
    def count(self):
        temp=self.top
        c=0
        while temp:
            c+=1
            
            temp=temp.next
        print("count is:",c)

s1=Stack()
s1.push(Node(30))
s1.push(Node(40))
s1.push(Node(50))
s1.push(Node(60))
s1.push(Node(70))

s1.print()
s1.cancel_ticket()
s1.search(30)
s1.count()
    

