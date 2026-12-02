class Node:
    def __init__(self,value):
        self.left=None
        self.data=value
        self.right=None
class BST:
    def __init__(self):
        self.root=None

    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
        else:
            temp=self.root

            while True:
                if new_node.data < temp.data:

                    if temp.left is None :
                        temp.left=new_node
                        return
                    else:
                        temp=temp.left
                else:

                    if  temp.right is None:
                        temp.right=new_node
                        return
                    else:
                        temp=temp.right





b1=BST()

b1.insert(Node(60))
b1.insert(Node(70))
b1.insert(Node(80))
b1.insert(Node(30))


    
print("root:",b1.root.data)
print("left:",b1.root.left.data)
print("right:",b1.root.right.data)



