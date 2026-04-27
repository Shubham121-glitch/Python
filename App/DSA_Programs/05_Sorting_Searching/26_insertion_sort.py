"""
Problem 26: Insertion Sort
Difficulty: Easy
Topic: Sorting
"""

def insertion_sort(arr):
    """Sort an array using insertion sort algorithm."""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        # Move elements of arr[0..i-1] that are greater than key
        # to one position ahead of their current position
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        
        arr[j + 1] = key
    
    return arr

# Example usage
if __name__ == "__main__":
    arr = [12, 11, 13, 5, 6]
    print(f"Original array: {arr}")
    print(f"Sorted array: {insertion_sort(arr.copy())}")
