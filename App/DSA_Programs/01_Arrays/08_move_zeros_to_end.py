"""
Problem 8: Move All Zeros to End
Difficulty: Easy
Topic: Arrays
"""

def move_zeros_to_end(arr):
    """Move all zeros to the end of the array."""
    count = 0
    
    # Move all non-zero elements to the front
    for i in range(len(arr)):
        if arr[i] != 0:
            arr[count] = arr[i]
            count += 1
    
    # Fill remaining positions with zeros
    while count < len(arr):
        arr[count] = 0
        count += 1
    
    return arr

# Example usage
if __name__ == "__main__":
    arr = [0, 1, 0, 3, 12, 0, 5]
    print(f"Original array: {arr}")
    print(f"After moving zeros: {move_zeros_to_end(arr.copy())}")
