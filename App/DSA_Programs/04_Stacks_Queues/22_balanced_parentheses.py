"""
Problem 22: Check Balanced Parentheses
Difficulty: Easy
Topic: Stacks
"""

def is_balanced(expression):
    """Check if parentheses in an expression are balanced."""
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    
    for char in expression:
        if char in '({[':
            stack.append(char)
        elif char in ')}]':
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
    
    return len(stack) == 0

# Example usage
if __name__ == "__main__":
    expressions = [
        "((()))",
        "(()",
        "{[()]}",
        "{[(])}",
        "((a+b)*(c-d))"
    ]
    
    for expr in expressions:
        print(f"'{expr}' is balanced: {is_balanced(expr)}")
