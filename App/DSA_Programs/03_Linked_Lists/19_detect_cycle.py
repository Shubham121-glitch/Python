"""
Problem 19: Detect Cycle in Linked List
Difficulty: Easy
Topic: Linked Lists
"""

class Node:
    """Node class for linked list."""
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    """Singly Linked List with cycle detection."""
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
    
    def has_cycle(self):
        """Detect cycle using Floyd's cycle detection algorithm."""
        if not self.head:
            return False
        
        slow = self.head
        fast = self.head
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            
            if slow == fast:
                return True
        
        return False

# Example usage
if __name__ == "__main__":
    # Without cycle
    ll1 = LinkedList()
    ll1.append(1)
    ll1.append(2)
    ll1.append(3)
    print(f"List without cycle: {ll1.has_cycle()}")
    
    # With cycle
    ll2 = LinkedList()
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    ll2.head = node1
    node1.next = node2
    node2.next = node3
    node3.next = node2  # Creates cycle
    print(f"List with cycle: {ll2.has_cycle()}")
