"""
Problem 30: Linear Search
Difficulty: Easy
Topic: Searching
"""

def linear_search(arr, target):
    """Search for a target value in an array using linear search."""
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1  # Target not found

# Example usage
if __name__ == "__main__":
    arr = [5, 8, 1, 3, 9, 2, 7, 4, 6]
    target = 9
    print(f"Array: {arr}")
    print(f"Searching for: {target}")
    result = linear_search(arr, target)
    if result != -1:
        print(f"Found at index: {result}")
    else:
        print("Not found")
