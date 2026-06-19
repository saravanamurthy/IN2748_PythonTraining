# Q4 – Palindrome Check

"""Implementation of a palindrome‑checking function.

The function returns ``True`` if the input string reads the same forwards and backwards.
Time Complexity: O(n)
Space Complexity: O(n) – due to the reversed copy.
"""

def is_palindrome(s: str) -> bool:
    """Return True if *s* is a palindrome.
    
    This simple implementation uses Python slicing to reverse the string.
    """
    return s == s[::-1]
