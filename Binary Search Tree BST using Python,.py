
# Experiment 8: Binary Search Tree

class Node:

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:

    # Insertion
    def insert(self, root, key):
        if root is None:
            return Node(key)

        if key < root.key:
            root.left = self.insert(root.left, key)

        elif key > root.key:
            root.right = self.insert(root.right, key)

        return root

    # Searching
    def search(self, root, key):
        if root is None or root.key == key:
            return root

        if key < root.key:
            return self.search(root.left, key)

        return self.search(root.right, key)

    # Inorder Traversal
    def inorder(self, root):
        if not root:
            return []

        return (self.inorder(root.left)
                + [root.key]
                + self.inorder(root.right))

    # Preorder Traversal
    def preorder(self, root):
        if not root:
            return []

        return ([root.key]
                + self.preorder(root.left)
                + self.preorder(root.right))

    # Postorder Traversal
    def postorder(self, root):
        if not root:
            return []

        return (self.postorder(root.left)
                + self.postorder(root.right)
                + [root.key])

    # Find Minimum Value Node
    def minValueNode(self, node):
        while node.left:
            node = node.left

        return node

    # Deletion
    def delete(self, root, key):
        if root is None:
            return root

        if key < root.key:
            root.left = self.delete(root.left, key)

        elif key > root.key:
            root.right = self.delete(root.right, key)

        else:
            if root.left is None:
                return root.right

            elif root.right is None:
                return root.left

            temp = self.minValueNode(root.right)
            root.key = temp.key

            root.right = self.delete(root.right, temp.key)

        return root


# Main Program

bst = BST()
root = None

for key in [50, 30, 20, 40, 70, 60, 80]:
    root = bst.insert(root, key)

print("Inorder Traversal:", bst.inorder(root))

print("Preorder Traversal:", bst.preorder(root))

print("Postorder Traversal:", bst.postorder(root))

print("Search 40:",
      "Found" if bst.search(root, 40) else "Not Found")

root = bst.delete(root, 20)

print("After deleting 20 (Inorder):", bst.inorder(root))
