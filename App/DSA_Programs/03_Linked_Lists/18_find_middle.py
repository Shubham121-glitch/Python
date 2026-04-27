"""
Problem 18: Find Middle Element of Linked List
Difficulty: Easy
Topic: Linked Lists
"""

class Node:
    """Node class for linked list."""
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    """Singly Linked List with middle element finder."""
    def __init__(self):
        self.head = None
    
    def append(self, data):
        """Add a node at the end."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node
    
    def find_middle(self):
        """Find the middle element using slow and fast pointers."""
        if not self.head:
            return None
        
        slow = self.head
        fast = self.head
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        return slow.data
    
    def display(self):
        """Display the linked list."""
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return " -> ".join(map(str, elements))

# Example usage
if __name__ == "__main__":
    ll = LinkedList()
    ll.append(1)
    ll.append(2)
    ll.append(3)
    ll.append(4)
    ll.append(5)
    print(f"Linked List: {ll.display()}")
    print(f"Middle element: {ll.find_middle()}")
