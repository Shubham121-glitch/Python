"""
Problem 23: Implement a Queue
Difficulty: Easy
Topic: Queues
"""

class Queue:
    """Queue implementation using a list."""
    def __init__(self):
        self.items = []
    
    def is_empty(self):
        """Check if queue is empty."""
        return len(self.items) == 0
    
    def enqueue(self, item):
        """Add an item to the rear of the queue."""
        self.items.append(item)
    
    def dequeue(self):
        """Remove and return the front item."""
        if not self.is_empty():
            return self.items.pop(0)
        return None
    
    def front(self):
        """Return the front item without removing it."""
        if not self.is_empty():
            return self.items[0]
        return None
    
    def size(self):
        """Return the number of items in the queue."""
        return len(self.items)

# Example usage
if __name__ == "__main__":
    queue = Queue()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)
    print(f"Queue size: {queue.size()}")
    print(f"Front element: {queue.front()}")
    print(f"Dequeued: {queue.dequeue()}")
    print(f"Queue size after dequeue: {queue.size()}")
