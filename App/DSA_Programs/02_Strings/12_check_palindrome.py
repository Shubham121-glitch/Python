"""
Problem 12: Check if String is Palindrome
Difficulty: Easy
Topic: Strings
"""

def is_palindrome(s):
    """Check if a string is a palindrome."""
    # Remove spaces and convert to lowercase
    s = s.replace(" ", "").lower()
    return s == s[::-1]

# Example usage
if __name__ == "__main__":
    test_strings = ["madam", "hello", "A man a plan a canal Panama", "racecar"]
    for s in test_strings:
        print(f"'{s}' is palindrome: {is_palindrome(s)}")
