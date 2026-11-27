
# Stack implementation using List

stack = []

def push():
    element = int(input("Enter element to push: "))
    stack.append(element)
    print(element, "inserted into stack")

def pop():
    if len(stack) == 0:
        print("Stack is Empty")
    else:
        print("Deleted element:", stack.pop())

def peek():
    if len(stack) == 0:
        print("Stack is Empty")
    else:
        print("Top element:", stack[-1])

def display():
    if len(stack) == 0:
        print("Stack is Empty")
    else:
        print("Stack elements:", stack[::-1])

while True:
    print("\n--- STACK OPERATIONS ---")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        push()
    elif choice == 2:
        pop()
    elif choice == 3:
        peek()
    elif choice == 4:
        display()
    elif choice == 5:
        print("Exiting Stack Program")
        break
    else:
        print("Invalid Choice")
