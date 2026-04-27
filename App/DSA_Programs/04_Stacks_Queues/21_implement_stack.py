"""
Problem 21: Implement a Stack
Difficulty: Easy
Topic: Stacks
"""

class Stack:
    """Stack implementation using a list."""
    def __init__(self):
        self.items = []
    
    def is_empty(self):
        """Check if stack is empty."""
        return len(self.items) == 0
    
    def push(self, item):
        """Add an item to the top of the stack."""
        self.items.append(item)
    
    def pop(self):
        """Remove and return the top item."""
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        """Return the top item without removing it."""
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def size(self):
        """Return the number of items in the stack."""
        return len(self.items)

# Example usage
if __name__ == "__main__":
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    print(f"Stack size: {stack.size()}")
    print(f"Top element: {stack.peek()}")
    print(f"Popped: {stack.pop()}")
    print(f"Stack size after pop: {stack.size()}")
