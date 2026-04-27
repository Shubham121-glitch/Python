"""
Problem 7: Find the Missing Number
Difficulty: Easy
Topic: Arrays
"""

def find_missing_number(arr, n):
    """Find the missing number in an array of 1 to n."""
    # Using sum formula: expected_sum - actual_sum
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    return expected_sum - actual_sum

# Example usage
if __name__ == "__main__":
    arr = [1, 2, 4, 5, 6]  # Missing 3
    n = 6
    print(f"Array: {arr}")
    print(f"Missing number: {find_missing_number(arr, n)}")
