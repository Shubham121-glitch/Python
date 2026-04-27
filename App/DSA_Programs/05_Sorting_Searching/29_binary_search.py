"""
Problem 29: Binary Search
Difficulty: Easy
Topic: Searching
"""

def binary_search(arr, target):
    """Search for a target value in a sorted array using binary search."""
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1  # Target not found

# Example usage
if __name__ == "__main__":
    arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    target = 23
    print(f"Array: {arr}")
    print(f"Searching for: {target}")
    result = binary_search(arr, target)
    if result != -1:
        print(f"Found at index: {result}")
    else:
        print("Not found")
