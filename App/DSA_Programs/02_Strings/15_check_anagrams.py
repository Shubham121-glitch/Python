"""
Problem 15: Check if Two Strings are Anagrams
Difficulty: Easy
Topic: Strings
"""

def are_anagrams(s1, s2):
    """Check if two strings are anagrams."""
    # Remove spaces and convert to lowercase
    s1 = s1.replace(" ", "").lower()
    s2 = s2.replace(" ", "").lower()
    
    # Check if lengths are equal
    if len(s1) != len(s2):
        return False
    
    # Compare sorted characters
    return sorted(s1) == sorted(s2)

# Example usage
if __name__ == "__main__":
    s1 = "listen"
    s2 = "silent"
    print(f"'{s1}' and '{s2}' are anagrams: {are_anagrams(s1, s2)}")
