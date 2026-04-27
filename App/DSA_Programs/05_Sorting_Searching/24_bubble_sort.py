"""
Problem 24: Bubble Sort
Difficulty: Easy
Topic: Sorting
"""

def bubble_sort(arr):
    """Sort an array using bubble sort algorithm."""
    n = len(arr)
    
    for i in range(n):
        # Last i elements are already sorted
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        # If no swapping occurred, array is sorted
        if not swapped:
            break
    
    return arr

# Example usage
if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original array: {arr}")
    print(f"Sorted array: {bubble_sort(arr.copy())}")
