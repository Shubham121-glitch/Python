"""
Problem 5: Count Even and Odd Numbers
Difficulty: Easy
Topic: Arrays
"""

def count_even_odd(arr):
    """Count even and odd numbers in an array."""
    even_count = 0
    odd_count = 0
    
    for num in arr:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    
    return even_count, odd_count

# Example usage
if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    even, odd = count_even_odd(arr)
    print(f"Array: {arr}")
    print(f"Even numbers: {even}")
    print(f"Odd numbers: {odd}")
