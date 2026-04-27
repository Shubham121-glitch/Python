"""
Problem 9: Find Maximum Subarray Sum (Kadane's Algorithm)
Difficulty: Easy
Topic: Arrays
"""

def max_subarray_sum(arr):
    """Find the maximum sum of a contiguous subarray using Kadane's Algorithm."""
    if not arr:
        return 0
    
    max_so_far = arr[0]
    current_max = arr[0]
    
    for i in range(1, len(arr)):
        current_max = max(arr[i], current_max + arr[i])
        max_so_far = max(max_so_far, current_max)
    
    return max_so_far

# Example usage
if __name__ == "__main__":
    arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print(f"Array: {arr}")
    print(f"Maximum subarray sum: {max_subarray_sum(arr)}")
