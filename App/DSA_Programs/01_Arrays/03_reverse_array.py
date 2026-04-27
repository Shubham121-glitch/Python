"""
Problem 3: Reverse an Array
Difficulty: Easy
Topic: Arrays
"""

def reverse_array(arr):
    """Reverse an array in-place."""
    left, right = 0, len(arr) - 1
    
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    
    return arr

# Example usage
if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]
    print(f"Original array: {arr}")
    print(f"Reversed array: {reverse_array(arr.copy())}")
