# Q5_anagram_check.py
"""
Two approaches to determine if two strings are anagrams:
1. Sort both strings and compare (O(n log n) time, O(n) space).
2. Use collections.Counter (hash map) to count characters (O(n) time, O(n) space).
The script provides both functions and a simple demo.
"""

from collections import Counter

def are_anagrams_sort(s1: str, s2: str) -> bool:
    """Return True if s1 and s2 are anagrams using sorting."""
    if len(s1) != len(s2):
        return False
    return sorted(s1) == sorted(s2)

def are_anagrams_counter(s1: str, s2: str) -> bool:
    """Return True if s1 and s2 are anagrams using Counter (hash map)."""
    return Counter(s1) == Counter(s2)

# Example usage (can be removed when importing as a module)
if __name__ == "__main__":
    a, b = "listen", "silent"
    print("Sort method:", are_anagrams_sort(a, b))
    print("Counter method:", are_anagrams_counter(a, b))
