"""
Problem 11: Reverse a String
Difficulty: Easy
Topic: Strings
"""

def reverse_string(s):
    """Reverse a string."""
    return s[::-1]

# Example usage
if __name__ == "__main__":
    s = "Hello World"
    print(f"Original: {s}")
    print(f"Reversed: {reverse_string(s)}")
