class Node:
    def __init__(self, data, color="RED"):
        self.data, self.color = data, color
        self.left = self.right = self.parent = None

class RBTree:
    def __init__(self): self.root = None

    def rotate_left(self, x):
        y = x.right; x.right = y.left
        if y.left: y.left.parent = x
        y.parent = x.parent
        if not x.parent: self.root = y
        elif x == x.parent.left: x.parent.left = y
        else: x.parent.right = y
        y.left, x.parent = x, y

    def rotate_right(self, x):
        y = x.left; x.left = y.right
        if y.right: y.right.parent = x
        y.parent = x.parent
        if not x.parent: self.root = y
        elif x == x.parent.right: x.parent.right = y
        else: x.parent.left = y
        y.right, x.parent = x, y

    def insert(self, data):
        node = Node(data); y = None; x = self.root
        while x: y, x = x, (x.left if node.data < x.data else x.right)
        node.parent = y
        if not y: self.root = node
        elif node.data < y.data: y.left = node
        else: y.right = node
        self.fix_insert(node)

    def fix_insert(self, z):
        while z.parent and z.parent.color == "RED":
            if z.parent == z.parent.parent.left:
                y = z.parent.parent.right
                if y and y.color == "RED":
                    z.parent.color = y.color = "BLACK"
                    z.parent.parent.color = "RED"; z = z.parent.parent
                else:
                    if z == z.parent.right: z = z.parent; self.rotate_left(z)
                    z.parent.color, z.parent.parent.color = "BLACK", "RED"
                    self.rotate_right(z.parent.parent)
            else:
                y = z.parent.parent.left
                if y and y.color == "RED":
                    z.parent.color = y.color = "BLACK"
                    z.parent.parent.color = "RED"; z = z.parent.parent
                else:
                    if z == z.parent.left: z = z.parent; self.rotate_right(z)
                    z.parent.color, z.parent.parent.color = "BLACK", "RED"
                    self.rotate_left(z.parent.parent)
        self.root.color = "BLACK"

    def inorder(self, node):
        if node:
            self.inorder(node.left)
            print(f"{node.data}({node.color})", end=" ")
            self.inorder(node.right)
values = [53, 107, 15, 39, 85, 27, 225, 125, 78, 55, 28]
tree = RBTree()
for v in values:
    tree.insert(v)
print("Inorder traversal with colours:")
tree.inorder(tree.root)