
# AVL Tree Implementation

# Node class
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


# Get height of node
def height(root):
    if root is None:
        return 0
    return root.height


# Calculate balance factor
def getBalance(root):
    if root is None:
        return 0
    return height(root.left) - height(root.right)


# Right Rotation
def rightRotate(y):
    x = y.left
    T2 = x.right

    x.right = y
    y.left = T2

    y.height = 1 + max(height(y.left), height(y.right))
    x.height = 1 + max(height(x.left), height(x.right))

    return x


# Left Rotation
def leftRotate(x):
    y = x.right
    T2 = y.left

    y.left = x
    x.right = T2

    x.height = 1 + max(height(x.left), height(x.right))
    y.height = 1 + max(height(y.left), height(y.right))

    return y


# Insert a node
def insert(root, key):

    if root is None:
        return Node(key)

    if key < root.key:
        root.left = insert(root.left, key)

    elif key > root.key:
        root.right = insert(root.right, key)

    else:
        return root

    root.height = 1 + max(height(root.left), height(root.right))

    balance = getBalance(root)

    # LL Case
    if balance > 1 and key < root.left.key:
        return rightRotate(root)

    # RR Case
    if balance < -1 and key > root.right.key:
        return leftRotate(root)

    # LR Case
    if balance > 1 and key > root.left.key:
        root.left = leftRotate(root.left)
        return rightRotate(root)

    # RL Case
    if balance < -1 and key < root.right.key:
        root.right = rightRotate(root.right)
        return leftRotate(root)

    return root


# Find minimum value node
def minValueNode(root):
    current = root

    while current.left is not None:
        current = current.left

    return current


# Delete a node
def delete(root, key):

    if root is None:
        return root

    if key < root.key:
        root.left = delete(root.left, key)

    elif key > root.key:
        root.right = delete(root.right, key)

    else:

        # Node with one child or no child
        if root.left is None:
            return root.right

        elif root.right is None:
            return root.left

        # Node with two children
        temp = minValueNode(root.right)

        root.key = temp.key

        root.right = delete(root.right, temp.key)

    if root is None:
        return root

    root.height = 1 + max(height(root.left), height(root.right))

    balance = getBalance(root)

    # LL Case
    if balance > 1 and getBalance(root.left) >= 0:
        return rightRotate(root)

    # LR Case
    if balance > 1 and getBalance(root.left) < 0:
        root.left = leftRotate(root.left)
        return rightRotate(root)

    # RR Case
    if balance < -1 and getBalance(root.right) <= 0:
        return leftRotate(root)

    # RL Case
    if balance < -1 and getBalance(root.right) > 0:
        root.right = rightRotate(root.right)
        return leftRotate(root)

    return root


# Search an element
def search(root, key):

    if root is None:
        return False

    if root.key == key:
        return True

    if key < root.key:
        return search(root.left, key)

    return search(root.right, key)


# Inorder Traversal
def inorder(root):

    if root is not None:
        inorder(root.left)
        print(root.key, end=" ")
        inorder(root.right)


# Main Program
root = None

while True:

    print("\n\n--- AVL TREE OPERATIONS ---")
    print("1. Insert")
    print("2. Delete")
    print("3. Search")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        key = int(input("Enter element to insert: "))
        root = insert(root, key)
        print("Element inserted successfully.")

    elif choice == 2:

        key = int(input("Enter element to delete: "))

        if search(root, key):
            root = delete(root, key)
            print("Element deleted successfully.")
        else:
            print("Element not found.")

    elif choice == 3:

        key = int(input("Enter element to search: "))

        if search(root, key):
            print("Element found.")
        else:
            print("Element not found.")

    elif choice == 4:

        print("Inorder Traversal: ", end="")
        inorder(root)
        print()

    elif choice == 5:

        print("Exiting program.")
        break

    else:
        print("Invalid choice!")
