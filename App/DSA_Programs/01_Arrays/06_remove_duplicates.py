"""
Problem 6: Remove Duplicates from Sorted Array
Difficulty: Easy
Topic: Arrays
"""

def remove_duplicates(arr):
    """Remove duplicates from a sorted array in-place."""
    if not arr:
        return 0
    
    write_index = 1
    
    for read_index in range(1, len(arr)):
        if arr[read_index] != arr[read_index - 1]:
            arr[write_index] = arr[read_index]
            write_index += 1
    
    return write_index

# Example usage
if __name__ == "__main__":
    arr = [1, 1, 2, 2, 3, 4, 4, 5]
    print(f"Original array: {arr}")
    new_length = remove_duplicates(arr)
    print(f"Array after removing duplicates: {arr[:new_length]}")
    print(f"New length: {new_length}")
