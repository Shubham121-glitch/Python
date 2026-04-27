"""
Problem 25: Selection Sort
Difficulty: Easy
Topic: Sorting
"""

def selection_sort(arr):
    """Sort an array using selection sort algorithm."""
    n = len(arr)
    
    for i in range(n):
        # Find the minimum element in unsorted portion
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        
        # Swap the found minimum element with the first element
        arr[i], arr[min_index] = arr[min_index], arr[i]
    
    return arr

# Example usage
if __name__ == "__main__":
    arr = [64, 25, 12, 22, 11]
    print(f"Original array: {arr}")
    print(f"Sorted array: {selection_sort(arr.copy())}")
