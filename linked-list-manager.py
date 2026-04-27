class Node:
    def __init__(self, data):
        self.data = data
        self.next: 'Node | None' = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insertAtBeginning(self, newData):
        newNode = Node(newData)
        newNode.next = self.head
        self.head = newNode
    
    def insertAtEnd(self, newData):
        newNode = Node(newData)

        if self.head is None:
            self.head = newNode
            return 
        
        tempLastNode = self.head
        while tempLastNode.next is not None:
            tempLastNode = tempLastNode.next
        tempLastNode.next = newNode
        
    def deleteNode(self, value):
        if self.head is None:
            return 
        
        if self.head.data == value:
            self.head = self.head.next
            return
        
        current = self.head
        while current and current.next:
            if current.next.data == value:
                current.next = current.next.next
                return 
            current = current.next

    def searchList(self, key):
        currentNode = self.head
        position = 1

        while currentNode:
            if currentNode.data == key:
                return position
            currentNode = currentNode.next
            position += 1
        return -1
    
    def reverseList(self):
        currentNode = self.head
        prev = None
        
        while currentNode:
            nextNode = currentNode.next
            currentNode.next = prev
            prev = currentNode
            currentNode = nextNode
        self.head = prev 

    def printList(self):
        current = self.head

        while  current is not None:
            print(current.data, end="")
            if current.next is not None:
                print(" -> ", end = "")
            current = current.next
        print()

ll = LinkedList()
while True:
    print("\n--- Linked List Manager ---")
    print("1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Delete Node")
    print("4. Search")
    print("5. Reverse")
    print("6. Display")
    print("7. Exit")

    choice = int(input("Enter choice: "))
    if choice == 1:
        value = int(input("Enter a value to insert at the beginning: "))
        ll.insertAtBeginning(value)
    elif choice == 2:
        value = int(input("Enter a value to insert at the end: "))
        ll.insertAtEnd(value)
    elif choice == 3:
        value = int(input("Enter a value to delete: ")) 
        ll.deleteNode(value)       
    elif choice == 4:
        value = int(input("Enter a value to search: "))
        result = ll.searchList(value)
        if result != -1:
            print("Found at position:", result)
        else:
            print("Not found")  
    elif choice == 5:
        ll.reverseList()
    elif choice == 6:
        ll.printList()
    elif choice == 7:
        print("Exit")
        print("Your final list:") 
        ll.printList()
        break
    else:
        print("Invalid choice. Please try again.")

