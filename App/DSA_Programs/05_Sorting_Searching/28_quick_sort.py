"""
Problem 28: Quick Sort
Difficulty: Medium
Topic: Sorting
"""

def quick_sort(arr):
    """Sort an array using quick sort algorithm."""
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)

# Example usage
if __name__ == "__main__":
    arr = [10, 7, 8, 9, 1, 5]
    print(f"Original array: {arr}")
    print(f"Sorted array: {quick_sort(arr.copy())}")
