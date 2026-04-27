"""
Problem 10: Find Intersection of Two Arrays
Difficulty: Easy
Topic: Arrays
"""

def find_intersection(arr1, arr2):
    """Find the intersection of two arrays."""
    set1 = set(arr1)
    set2 = set(arr2)
    return list(set1 & set2)

# Example usage
if __name__ == "__main__":
    arr1 = [1, 2, 2, 3, 4, 5]
    arr2 = [2, 4, 4, 6, 7]
    print(f"Array 1: {arr1}")
    print(f"Array 2: {arr2}")
    print(f"Intersection: {find_intersection(arr1, arr2)}")
