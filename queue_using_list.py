
# Queue implementation using List

queue = []

def enqueue():
    element = int(input("Enter element to insert: "))
    queue.append(element)
    print(element, "inserted into queue")

def dequeue():
    if len(queue) == 0:
        print("Queue is Empty")
    else:
        print("Deleted element:", queue.pop(0))

def front():
    if len(queue) == 0:
        print("Queue is Empty")
    else:
        print("Front element:", queue[0])

def display():
    if len(queue) == 0:
        print("Queue is Empty")
    else:
        print("Queue elements:", queue)

while True:
    print("\n--- QUEUE OPERATIONS ---")
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Front")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        enqueue()
    elif choice == 2:
        dequeue()
    elif choice == 3:
        front()
    elif choice == 4:
        display()
    elif choice == 5:
        print("Exiting Queue Program")
        break
    else:
        print("Invalid Choice")
