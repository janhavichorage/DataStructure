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
        temp=self.top
        print("booked tickit id:")
        while temp:
            print(temp.data)
            temp=temp.next
    def pop(self):
        if self.isempty():
            print("stack is empty")
            return None
        else:
            temp=self.top
            canselled=temp.data
            self.top=self.top=next
            temp=None
            return canselled
