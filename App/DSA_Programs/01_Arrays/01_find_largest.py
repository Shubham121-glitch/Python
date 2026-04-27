"""
Problem 1: Find the Largest Element in an Array
Difficulty: Easy
Topic: Arrays
"""

def find_largest(arr):
    """Find the largest element in an array."""
    if not arr:
        return None
    
    largest = arr[0]
    for num in arr:
        if num > largest:
            largest = num
    return largest

# Example usage
if __name__ == "__main__":
    arr = [3, 7, 2, 9, 4, 1]
    print(f"Array: {arr}")
    print(f"Largest element: {find_largest(arr)}")
