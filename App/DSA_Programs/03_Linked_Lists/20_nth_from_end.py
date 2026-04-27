"""
Problem 20: Find Nth Node from End
Difficulty: Easy
Topic: Linked Lists
"""

class Node:
    """Node class for linked list."""
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    """Singly Linked List with Nth from end finder."""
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
    
    def nth_from_end(self, n):
        """Find the Nth node from the end using two pointers."""
        if not self.head:
            return None
        
        first = self.head
        second = self.head
        
        # Move first pointer n steps ahead
        for _ in range(n):
            if not first:
                return None
            first = first.next
        
        # Move both pointers until first reaches the end
        while first:
            first = first.next
            second = second.next
        
        return second.data
    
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
    print(f"2nd node from end: {ll.nth_from_end(2)}")
    print(f"4th node from end: {ll.nth_from_end(4)}")
