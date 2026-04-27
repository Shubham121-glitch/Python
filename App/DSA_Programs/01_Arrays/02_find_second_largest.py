"""
Problem 2: Find the Second Largest Element
Difficulty: Easy
Topic: Arrays
"""

def find_second_largest(arr):
    """Find the second largest element in an array."""
    if len(arr) < 2:
        return None
    
    first = second = float('-inf')
    
    for num in arr:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num
    
    return second if second != float('-inf') else None

# Example usage
if __name__ == "__main__":
    arr = [12, 35, 1, 10, 34, 1]
    print(f"Array: {arr}")
    print(f"Second largest: {find_second_largest(arr)}")
