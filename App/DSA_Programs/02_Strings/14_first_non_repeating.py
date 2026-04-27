"""
Problem 14: Find First Non-Repeating Character
Difficulty: Easy
Topic: Strings
"""

def first_non_repeating(s):
    """Find the first non-repeating character in a string."""
    char_count = {}
    
    # Count occurrences of each character
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1
    
    # Find first character with count 1
    for char in s:
        if char_count[char] == 1:
            return char
    
    return None

# Example usage
if __name__ == "__main__":
    s = "swiss"
    result = first_non_repeating(s)
    print(f"String: '{s}'")
    print(f"First non-repeating character: {result}")
