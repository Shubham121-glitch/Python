"""
Problem 4: Find the Sum of All Elements
Difficulty: Easy
Topic: Arrays
"""

def find_sum(arr):
    """Calculate the sum of all elements in an array."""
    total = 0
    for num in arr:
        total += num
    return total

# Example usage
if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]
    print(f"Array: {arr}")
    print(f"Sum: {find_sum(arr)}")
