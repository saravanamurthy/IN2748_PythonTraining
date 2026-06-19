# Balanced parentheses / brackets checker

def is_balanced(s: str) -> bool:
    """Return True if the string `s` contains balanced parentheses and brackets.
    Supports (), [], {}. Uses a stack (list) for O(n) time and O(n) space.
    """
    stack = []
    mapping = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in mapping.values():  # opening brackets
            stack.append(ch)
        elif ch in mapping:  # closing brackets
            if not stack or stack[-1] != mapping[ch]:
                return False
            stack.pop()
    return not stack

# Example usage
if __name__ == "__main__":
    tests = ["([])", "([)]", "{[()]}", "{[(])}", ""]
    for t in tests:
        print(f"{t!r}: {is_balanced(t)}")
