
class Node:

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:

    def __init__(self):
        self.root = None

    def insert(self, data):

        new_node = Node(data)

        if self.root is None:
            self.root = new_node
            return

        current = self.root

        while True:

            if data < current.data:

                if current.left is None:
                    current.left = new_node
                    return

                current = current.left

            elif data > current.data:

                if current.right is None:
                    current.right = new_node
                    return

                current = current.right

            else:
                print("Duplicate value is not allowed")
                return



b1 = BST()

b1.insert(100)
b1.insert(10)
b1.insert(150)
b1.insert(5)
b1.insert(20)


