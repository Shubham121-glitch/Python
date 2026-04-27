"""
Problem 13: Count Vowels and Consonants
Difficulty: Easy
Topic: Strings
"""

def count_vowels_consonants(s):
    """Count vowels and consonants in a string."""
    vowels = 0
    consonants = 0
    
    for char in s.lower():
        if char.isalpha():
            if char in 'aeiou':
                vowels += 1
            else:
                consonants += 1
    
    return vowels, consonants

# Example usage
if __name__ == "__main__":
    s = "Hello World"
    vowels, consonants = count_vowels_consonants(s)
    print(f"String: '{s}'")
    print(f"Vowels: {vowels}")
    print(f"Consonants: {consonants}")
