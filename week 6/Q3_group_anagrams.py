# Q3 – Group anagrams together from a list of strings

from collections import defaultdict

def group_anagrams(strs):
    """Group words that are anagrams of each other.
    Uses sorted characters as the hash key for grouping.
    Time Complexity: O(n * k log k) where n = number of strings, k = max string length.
    Space Complexity: O(n * k)
    """
    groups = defaultdict(list)
    for word in strs:
        key = ''.join(sorted(word))
        groups[key].append(word)
    return list(groups.values())


if __name__ == "__main__":
    words = ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']
    result = group_anagrams(words)
    print("Grouped anagrams:")
    for group in result:
        print(" ", group)
    # Expected: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
